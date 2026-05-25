import re
import argparse


parser = argparse.ArgumentParser(description="Fix Citi Credit Card OFX file.")
parser.add_argument("filename", help="The path to the ofx file you want fix")
args = parser.parse_args()

sub_dict = {"BANKACCTFROM": "CCACCTFROM",
            "STMTRS": "CCSTMTRS",
            "STMTTRNRS": "CCSTMTTRNRS",
            "BANKMSGSRSV1": "CREDITCARDMSGSRSV1"}
pattern = re.compile("|".join(re.escape(k) for k in sub_dict.keys()))

with open(args.filename, 'r+') as file:
    ofx = file.read()
    result = pattern.sub(lambda m: sub_dict[m.group(0)], ofx)
    file.seek(0)
    file.write(result)
    file.truncate()
