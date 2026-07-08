There is an Apache-style access log at `/app/access.log` in the working directory.
Analyze the traffic it records and write a JSON summary report to `/app/report.json`
containing exactly these three keys:

- `total_requests` (integer): the total number of request lines in the log.
- `unique_ips` (integer): the number of distinct client IP addresses that made requests.
- `top_path` (string): the request path (e.g. `/index.html`) that was requested most often.

Your submission is correct when all of the following hold:

1. `/app/report.json` exists and contains a single valid JSON object.
2. That object has the keys `total_requests`, `unique_ips`, and `top_path`, with the types
   described above.
3. `total_requests` equals the number of non-empty lines in `/app/access.log`.
4. `unique_ips` equals the number of distinct IP addresses (the first field of each log line).
5. `top_path` equals the most frequently requested path, parsed from the quoted request line
   (e.g. the `/index.html` in `"GET /index.html HTTP/1.1"`). Ties may be broken arbitrarily.
