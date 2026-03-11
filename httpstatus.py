#!/usr/bin/env python3
"""httpstatus - HTTP status code reference and lookup.

Single-file, zero-dependency CLI.
"""

import sys
import argparse

CODES = {
    100: ("Continue", "Server received headers, client should send body"),
    101: ("Switching Protocols", "Server switching to requested protocol"),
    200: ("OK", "Request succeeded"),
    201: ("Created", "Resource created successfully"),
    202: ("Accepted", "Request accepted for processing"),
    204: ("No Content", "Success with no response body"),
    206: ("Partial Content", "Range request served"),
    301: ("Moved Permanently", "Resource permanently moved to new URL"),
    302: ("Found", "Resource temporarily at different URL"),
    303: ("See Other", "Redirect to GET another URI"),
    304: ("Not Modified", "Cached version still valid"),
    307: ("Temporary Redirect", "Redirect preserving method"),
    308: ("Permanent Redirect", "Permanent redirect preserving method"),
    400: ("Bad Request", "Malformed request syntax"),
    401: ("Unauthorized", "Authentication required"),
    403: ("Forbidden", "Server refuses to authorize"),
    404: ("Not Found", "Resource not found"),
    405: ("Method Not Allowed", "HTTP method not supported"),
    406: ("Not Acceptable", "Cannot produce acceptable response"),
    408: ("Request Timeout", "Client took too long"),
    409: ("Conflict", "Request conflicts with current state"),
    410: ("Gone", "Resource permanently removed"),
    411: ("Length Required", "Content-Length header required"),
    413: ("Payload Too Large", "Request body exceeds limit"),
    414: ("URI Too Long", "Request URI exceeds limit"),
    415: ("Unsupported Media Type", "Content type not supported"),
    418: ("I'm a Teapot", "RFC 2324 — server refuses to brew coffee"),
    422: ("Unprocessable Entity", "Syntax OK but semantically invalid"),
    429: ("Too Many Requests", "Rate limit exceeded"),
    451: ("Unavailable For Legal Reasons", "Blocked for legal reasons"),
    500: ("Internal Server Error", "Unexpected server error"),
    501: ("Not Implemented", "Server doesn't support the method"),
    502: ("Bad Gateway", "Invalid response from upstream"),
    503: ("Service Unavailable", "Server temporarily overloaded"),
    504: ("Gateway Timeout", "Upstream server timed out"),
    507: ("Insufficient Storage", "Server cannot store the representation"),
    511: ("Network Authentication Required", "Client must authenticate to network"),
}

CLASSES = {
    1: "ℹ️  Informational",
    2: "✅ Success",
    3: "↪️  Redirection",
    4: "❌ Client Error",
    5: "💥 Server Error",
}


def cmd_lookup(args):
    code = args.code
    if code in CODES:
        name, desc = CODES[code]
        cls = CLASSES.get(code // 100, "Unknown")
        print(f"  {code} {name}")
        print(f"  Class: {cls}")
        print(f"  {desc}")
    else:
        cls = CLASSES.get(code // 100, "Unknown")
        print(f"  {code} — Unknown status code")
        print(f"  Class: {cls}")


def cmd_list(args):
    filter_class = args.filter
    for code in sorted(CODES):
        if filter_class and code // 100 != filter_class:
            continue
        name, desc = CODES[code]
        print(f"  {code}  {name:30s}  {desc}")


def cmd_search(args):
    query = " ".join(args.query).lower()
    found = 0
    for code, (name, desc) in sorted(CODES.items()):
        if query in name.lower() or query in desc.lower():
            print(f"  {code}  {name:30s}  {desc}")
            found += 1
    if not found:
        print(f"  No codes matching '{query}'")


def main():
    p = argparse.ArgumentParser(prog="httpstatus", description="HTTP status code reference")
    sub = p.add_subparsers(dest="cmd")
    s = sub.add_parser("lookup", aliases=["l"], help="Look up status code")
    s.add_argument("code", type=int)
    s = sub.add_parser("list", help="List all codes")
    s.add_argument("-c", "--filter", type=int, choices=[1,2,3,4,5], help="Filter by class")
    s = sub.add_parser("search", aliases=["s"], help="Search codes")
    s.add_argument("query", nargs="+")
    args = p.parse_args()
    if not args.cmd: p.print_help(); return 1
    cmds = {"lookup": cmd_lookup, "l": cmd_lookup, "list": cmd_list, "search": cmd_search, "s": cmd_search}
    return cmds[args.cmd](args) or 0


if __name__ == "__main__":
    sys.exit(main())
