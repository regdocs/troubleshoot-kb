"""Add machine-readable front matter to each product README and build the KB index.

Run with: python3 -I build_index.py
Counts and dates come from the ticket digests. Summaries and problems come from the READMEs.
"""

import collections
import json
import os
import re

KB = os.path.dirname(os.path.abspath(__file__))
DIGESTS = os.path.expanduser(
	"~/Work-Journal/2026/assets/2026-W50/troubleshoot-kb/raw-2026"
)
EXCLUDED_TYPES = {"Security"}  # Security tickets are left out of the knowledge base.
FRONT_MATTER = re.compile(r"\A---\n.*?\n---\n", re.S)


def products():
	for slug in sorted(os.listdir(KB)):
		path = os.path.join(KB, slug, "README.md")
		if os.path.isfile(path):
			yield slug, path


def digest_stats(slug):
	path = os.path.join(DIGESTS, f"{slug}.digest.txt")
	counts = collections.Counter()
	dates = []
	total = 0
	with open(path) as f:
		for line in f:
			parts = line.split(" | ")
			if len(parts) < 4:
				continue
			ticket_type, date = parts[2], parts[1]
			if ticket_type in EXCLUDED_TYPES:
				continue
			total += 1
			counts[ticket_type if ticket_type != "-" else "(none)"] += 1
			dates.append(date)
	return {
		"ticket_count": total,
		"period_start": min(dates) if dates else None,
		"period_end": max(dates) if dates else None,
		"ticket_types": dict(counts.most_common()),
	}


def body_of(text):
	return FRONT_MATTER.sub("", text, count=1)


def parse(body):
	lines = body.splitlines()
	name = next((ln[2:].strip() for ln in lines if ln.startswith("# ")), "")
	summary = ""
	for i, ln in enumerate(lines):
		if ln.startswith("# "):
			for para in lines[i + 1 :]:
				if para.strip() and not para.startswith("#"):
					summary = para.strip()
					break
			break
	problems = []
	in_common = False
	for ln in lines:
		if ln.startswith("## "):
			in_common = ln.strip() == "## Common problems"
			continue
		if in_common and ln.startswith("### "):
			title = ln[4:].strip()
			refs = re.findall(r"\b\d{5}\b", title)
			clean = re.sub(r"\s*\([\d,\s]+\)\s*$", "", title)
			problems.append({"title": clean, "ticket_refs": refs})
	return name, summary, problems


def front_matter(entry):
	fields = [
		("title", entry["name"]),
		("slug", entry["slug"]),
		("source", "Frappe support helpdesk, HD Ticket records"),
		("period_start", entry["stats"]["period_start"]),
		("period_end", entry["stats"]["period_end"]),
		("ticket_count", entry["stats"]["ticket_count"]),
		("summary", entry["summary"][:300]),
	]
	out = ["---"]
	for key, value in fields:
		out.append(f"{key}: {json.dumps(value, ensure_ascii=False)}")
	out.append("---")
	return "\n".join(out) + "\n"


def main():
	index = []
	for slug, path in products():
		with open(path) as f:
			text = f.read()
		body = body_of(text)
		name, summary, problems = parse(body)
		entry = {
			"slug": slug,
			"name": name,
			"path": f"{slug}/README.md",
			"summary": summary,
			"stats": digest_stats(slug),
			"problems": problems,
		}
		index.append(entry)
		with open(path, "w") as f:
			f.write(front_matter(entry) + "\n" + body.lstrip("\n"))

	index.sort(key=lambda e: -e["stats"]["ticket_count"])
	with open(os.path.join(KB, "index.json"), "w") as f:
		json.dump({"products": index}, f, indent=2, ensure_ascii=False)
		f.write("\n")

	rows = [
		"| Product | Tickets | Period | Read |",
		"| --- | ---: | --- | --- |",
	]
	for e in index:
		s = e["stats"]
		period = f"{s['period_start']} to {s['period_end']}"
		rows.append(f"| {e['name']} | {s['ticket_count']} | {period} | [{e['path']}]({e['path']}) |")
	readme = [
		"---",
		'title: "Troubleshoot knowledge base"',
		'slug: "index"',
		'summary: "Support knowledge by Frappe product, built from support tickets. Start here and open the product README."',
		"---",
		"",
		"# Troubleshoot knowledge base",
		"",
		"Support knowledge by product, built from support tickets from 1 January to 11 December 2026.",
		"Each product has one README with the same sections: Scope, Common problems,",
		"Known bugs and limits, Hand off to a person, and Ask the user first.",
		"",
		"Machine-readable index: [index.json](index.json). Lists every product, its ticket counts,",
		"and each common problem with its ticket references.",
		"",
		"## Products",
		"",
		*rows,
		"",
		"## Rules for agents",
		"",
		"- Read the product README before you answer. Use the Common problems section first.",
		"- Ask the user for the facts in Ask the user first before you suggest a fix.",
		"- Hand off to a person for anything in Hand off to a person.",
		"- Fixes marked Suggested are not confirmed. Say so when you give them.",
		"- Ticket numbers are references only. Do not quote customer details.",
		"",
	]
	with open(os.path.join(KB, "README.md"), "w") as f:
		f.write("\n".join(readme))

	llms = ["# Troubleshoot knowledge base", "", "> Support knowledge by Frappe product, from support tickets.", ""]
	llms.append("## Products")
	for e in index:
		llms.append(f"- [{e['name']}]({e['path']}): {e['summary'][:200]}")
	with open(os.path.join(KB, "llms.txt"), "w") as f:
		f.write("\n".join(llms) + "\n")

	print(f"products: {len(index)}")
	for e in index:
		print(e["slug"], e["stats"]["ticket_count"], len(e["problems"]))


if __name__ == "__main__":
	main()
