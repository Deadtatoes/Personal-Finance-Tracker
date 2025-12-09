

# import pandas as pd
# import os 
# import requests

# print(f"Pandas Version: {pd.__version__}")

# # Load CSV file
# desktopPath = os.path.expanduser('~/Desktop/untitled.csv')
# df = pd.read_csv(desktopPath)

# print("Columns:", df.columns.tolist())

# # Add 'merchantProductId' column if missing
# if 'productName' not in df.columns:
#     df['productName'] = None

# url = 'https://apis.itcsrvc.com/merchant-catalogue/merchant/products'
# headers = {'x-api-key': 'fYdIZqY5cE3NiUN2FmVry2Gi3TX8WdsE4KD3OC6g'}
# failures = []

# # Loop through DataFrame rows with index
# for index, row in df.iterrows():
#     merchant_id = row['merchant_id']
#     institution = row['instituition']
#     params = {'merchantId': merchant_id}
#     print(f"Merchant ID: {merchant_id} for institution: {institution}")

#     try:
#         response = requests.get(url, params=params, headers=headers)
#         data = response.json()

#         if data.get('responseCode') == 200:
#             items = data.get("data", {}).get("data", [])
#             if items:
#                 merchant_product_name = items[0].get('name')
#                 df.at[index, 'productName'] = merchant_product_name
#                 print(f"✅ Found Product name for '{institution}': {merchant_product_name}")
#             else:
#                 print(f"❌ No data found for '{institution}'")
#                 failures.append(institution)
#         else:
#             print(f"⚠️ Request failed for institution: '{institution}' (responseCode: {data.get('responseCode')})")
#             failures.append(institution)

#     except Exception as error:
#         print(f"❗Failure hitting merchant catalogue endpoint for '{institution}' with error: {error}")
#         failures.append(institution)

# # Save the updated DataFrame
# output_path = os.path.expanduser('~/Desktop/new_mappings_updated+merchantProduct.csv')
# df.to_csv(output_path, index=False)

# # Report failures
# print(f"\n❌ Failed attempts = {failures}")
# print(f"🔢 Length of failures: {len(failures)}")


import pandas as pd
import os
import requests
import json

# Load CSV file
desktop_path = os.path.expanduser('~/Desktop/untitled.csv')
df = pd.read_csv(desktop_path)

# Prepare final flattened DataFrame
flattened_data = []

# API details
url = 'https://apis.itcsrvc.com/merchant-catalogue/merchant/products'
headers = {'x-api-key': 'fYdIZqY5cE3NiUN2FmVry2Gi3TX8WdsE4KD3OC6g'}

failures = []

# Loop through each row in input
for index, row in df.iterrows():
    inst_id = row['inst_id']
    institution = row['instituition']
    merchant_id = row['merchant_id']
    params = {'merchantId': merchant_id}

    print(f"\n🔍 Querying for: {institution} (merchant_id: {merchant_id})")

    try:
        response = requests.get(url, params=params, headers=headers)
        data = response.json()

        if data.get('responseCode') == 200:
            items = data.get("data", {}).get("data", [])

            if items:
                for item in items:
                    product_id = item.get('merchantProductId')
                    product_name = item.get('name')

                    if product_id and product_name:
                        flattened_data.append({
                            'inst_id': inst_id,
                            'instituition': institution,
                            'merchant_id': merchant_id,
                            'merchant_product_id': product_id,
                            'product_name': product_name
                        })
                print(f" Found {len(items)} products for '{institution}'")
            else:
                print(f" No product data for '{institution}'")
                failures.append(institution)
        else:
            print(f"⚠️ API failure for '{institution}' - responseCode: {data.get('responseCode')}")
            failures.append(institution)

    except Exception as error:
        print(f"❗ Error for '{institution}': {error}")
        failures.append(institution)

# Convert to DataFrame
flattened_df = pd.DataFrame(flattened_data)

# Save to new CSV
output_path = os.path.expanduser('~/Desktop/expanded_merchant_products.csv')
flattened_df.to_csv(output_path, index=False)

print(f"\nAll done. Saved to: {output_path}")
print(f"Total failures: {len(failures)}")
if failures:
    print("Failed institutions:", failures)

