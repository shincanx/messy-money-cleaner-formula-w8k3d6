import os

ENTRY = r'''THE MESSY-MONEY CLEANER (Google Sheets)
Paste in B2; one spill cleans the whole column:
=ARRAYFORMULA(IF(A2:A="","",IFERROR(IF(REGEXMATCH(TRIM(A2:A),"^\(.*\)$"),-1,1)*VALUE(REGEXREPLACE(A2:A,"[^0-9.\-]","")),"check")))
Example (A -> B):
$1,240.50 -> 1240.5
85 USD -> 85
approx 300 -> 300
($300) -> -300
(blank) -> (blank)
n/a -> check
When: a bank/CSV export arrives as text and SUM returns 0 — convert every amount in one spill instead of retyping the column, then sum/sort/filter B.
Error checklist:
- Wrong range: start at A2 below a header; keep dates/IDs out of A or they convert too.
- Text, not numbers: "check" means no digits survived — fix that row by hand, never sum past it.
- Empty cells stay blank, not zero, so AVERAGE/COUNTA stay honest.
- Locale: built for 1,240.50; European 1.240,50 needs dots/commas swapped first.
'''

def main():
    path = os.path.join(os.environ["MAKEFUN_OUTPUT_DIR"], "entry.txt")
    with open(path, "w", encoding="utf-8") as out:
        out.write(ENTRY)

if __name__ == "__main__":
    main()
