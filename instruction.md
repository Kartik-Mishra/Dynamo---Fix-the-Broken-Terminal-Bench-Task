Please analyze the Apache-style access log located at `/app/access.log` and summarize the traffic.

You must output a JSON report containing the summary statistics.

Success criteria:
1. The output report must be saved exactly at the absolute path `/app/report.json` and contain valid JSON.
2. The JSON report must contain the key "total_requests" with the total number of requests in the log as an integer.
3. The JSON report must contain the key "unique_ips" with the count of unique client IP addresses as an integer.
4. The JSON report must contain the key "top_path" with the most frequently requested URL path as a string.
