import pandas as pd


file_path = r"C:\Users\IT - Database\Downloads\Uspa Kids Jul'25.xlsx"


df = pd.read_excel(file_path)


if "Remarks" not in df.columns:
    df["Remarks"] = None


offer_rules = {
    "B1-20%, B1-G1": {1: 20, "B1-G1": "Free"},
    "B1-20%, B2-30%, B3-G2": {1: 20, 2: 30, "B3-G2": "G2"},
    "B1-20%, B2-30%, B2-G2": {1: 20, 2: 30, "B2-G2": "G2"},
    "B1-30%, B2-40%, B1-G1": {1: 30, 2: 40, "B1-G1": "Free"}
}

ef check_bill(bill_df):
    offers = bill_df["Offer"].unique()
    discounts = bill_df["Discount %"].tolist()

    
    if all(d == 0 for d in discounts):
        remark = "Fresh"
    else:
        remark = "EOSS"

 
    matched_offer = False
    for off in offers:
        for rule_name, conditions in offer_rules.items():
            if rule_name in str(off):
                matched_offer = True
                valid_discounts = [v for v in conditions.values() if isinstance(v, (int, float))]
                
                if not all((d in valid_discounts or d == 0) for d in discounts):
                    remark = "Mismatch"
                break

    
    if not matched_offer and any(d > 0 for d in discounts):
        remark = "EOSS"

    
    bill_df["Remarks"] = remark
    return bill_df


processed_df = []
for bill_no, bill_data in df.groupby("Bill No"):
    processed_df.append(check_bill(bill_data))


final_df = pd.concat(processed_df).reset_index(drop=True)


output_path = file_path.replace(".xlsx", "_Processed.xlsx")
final_df.to_excel(output_path, index=False)

print(f"✅ Process complete! File saved at: {output_path}")
