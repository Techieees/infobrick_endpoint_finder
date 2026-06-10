import requests

url = "https://site.infobric.com/Site/Panels/Reports/Parts/ReportsMainContent.aspx?id=97fc427b-8552-4106-960e-5964274539f0&title=Staff+List+Byggherreforskriften"

headers = {
    "Cookie": """ASP.NET_SessionId=md2or0wdmd0jbodt44wke1af; .ASPXAUTH=E3DDC56E40256B01AB29563AF69CD9D69AEB268C55B3FDFF7886C849FBB13E1CDEE78E24F5FE98CFC72B5801BE406556358DF3923CA25D8DF6822A35E7E07694F7748EAA93243FEEA0BF2A03CCE79C000C63E60838EB802352AE7384A6557B60F4F3189C1E38A7F43CD518678DBCFB1B34580C9A1174A59192DD8DA6F9C8936D""",
    "User-Agent": "Mozilla/5.0"
}

r = requests.get(url, headers=headers)

print("Status:", r.status_code)

with open("infobric_test.html", "w", encoding="utf-8") as f:
    f.write(r.text)

print(r.text[:1000])