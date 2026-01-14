import http.client

conn = http.client.HTTPSConnection("dataforseo-dataforseo-rank-tracker-and-serp-v1.p.rapidapi.com")

payload = "[{\"depth\":10,\"keyword\":\"bill gates\",\"language_name\":\"English\",\"location_name\":\"London,England,United Kingdom\"}]"

headers = {
    'x-rapidapi-key': "6ae3b59501mshe61bf66afd38d27p152f5fjsnb0bb04ab2138",
    'x-rapidapi-host': "dataforseo-dataforseo-rank-tracker-and-serp-v1.p.rapidapi.com",
    'Content-Type': "application/json"
}

conn.request("POST", "/v3/serp/google/organic/live/advanced", payload, headers)

res = conn.getresponse()
data = res.read()

print(data.decode("utf-8"))