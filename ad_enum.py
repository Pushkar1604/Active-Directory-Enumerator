#!/usr/bin/env python3
"""
Active Directory Enumerator (lab-only)
- Connects to an AD LDAP server and lists users and groups
Usage:
  python ad_enum.py --host dc.example.local --user 'EXAMPLE\\svc_account' --password 'Passw0rd!'
Notes:
  - Use LDAPS (port 636) where possible. Only run in lab or with permission.
"""
import argparse
from ldap3 import Server, Connection, ALL, NTLM, Tls
import ssl

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--host", required=True)
    parser.add_argument("--user", required=True, help="domain\\user or UPN")
    parser.add_argument("--password", required=True)
    parser.add_argument("--use_ssl", action="store_true")
    args = parser.parse_args()

    server = Server(args.host, get_info=ALL, use_ssl=args.use_ssl)
    conn = Connection(server, user=args.user, password=args.password, authentication=NTLM if "\\" in args.user else None, auto_bind=True)
    # search base from root DSE
    base = conn.server.info.other.get('defaultNamingContext')
    if isinstance(base, list):
        base = base[0]
    print("Base DN:", base)
    # search users
    conn.search(search_base=base, search_filter='(objectClass=user)', attributes=['sAMAccountName','displayName','memberOf'])
    print("Users found:", len(conn.entries))
    for e in conn.entries[:50]:
        print(e.sAMAccountName, "-", e.displayName)
    # search groups
    conn.search(search_base=base, search_filter='(objectClass=group)', attributes=['cn','member'])
    print("Groups found:", len(conn.entries))
    for g in conn.entries[:50]:
        print("Group:", g.cn)

if __name__ == "__main__":
    main()
