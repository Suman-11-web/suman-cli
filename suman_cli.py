#!/usr/bin/env python3
"""Suman CLI — a small, dependency-free terminal portfolio."""
import argparse

VERSION = "1.0.0"
WEBSITE = "https://thesuman.in"
GITHUB = "https://github.com/Suman-11-web"
PROJECTS = {
    "sampattupay": ("SampattuPay (formerly PayLoom)", "Checkout, reconciliation and Mini Store software.", "https://sampattupay.thesuman.in"),
    "pocketops": ("PocketOps", "Android-first cloud and DevOps management project.", None),
    "sutra-ai": ("Sutra AI", "Experimental AI model family and playground.", None),
    "orbital": ("ORBITAL", "Cloud platform development project.", None),
    "nexora": ("Nexora", "Dynamic DNS management project.", None),
    "deploypilot": ("DeployPilot", "Developer deployment tools project.", None),
    "namma-mysore": ("Namma Mysore", "3D open-world Mysuru game project.", None),
    "sui-css": ("SUI.css", "Custom frontend CSS framework.", None),
    "study-share": ("Study Share", "Study resource sharing project.", "https://studyshare.thesuman.in"),
}
SKILLS = {
    "Languages": "Python, JavaScript, TypeScript, Kotlin, C++",
    "Frontend": "React, Next.js, Vite, Tailwind CSS, HTML, CSS",
    "Backend": "Django, Flask, REST APIs",
    "Databases": "SQLite, PostgreSQL, MySQL",
    "Cloud & DevOps": "AWS, Docker, Nginx, Git, Linux",
    "Mobile": "Android, Jetpack Compose",
}


def print_projects():
    print("Suman — Projects\n")
    for key, (name, description, url) in PROJECTS.items():
        print(f"{name} [{key}]")
        print(f"  {description}")
        if url:
            print(f"  {url}")
        print()


def main():
    parser = argparse.ArgumentParser(prog="suman", description="Suman's developer portfolio in your terminal.")
    parser.add_argument("--version", action="version", version=f"Suman CLI {VERSION}")
    sub = parser.add_subparsers(dest="command")
    for command, description in {
        "projects": "List projects",
        "website": "Print the portfolio URL",
        "github": "Print the GitHub profile URL",
        "about": "Show developer introduction",
        "skills": "List technical skills",
        "links": "Show public portfolio links",
        "version": "Show the CLI version",
        "help": "Show available commands",
    }.items():
        sub.add_parser(command, help=description)
    project = sub.add_parser("project", help="Show a specific project")
    project.add_argument("name", choices=sorted(PROJECTS), help="Project identifier")
    args = parser.parse_args()
    if args.command == "projects":
        print_projects()
    elif args.command == "project":
        name, description, url = PROJECTS[args.name]
        print(f"{name}\n{description}")
        if url:
            print(url)
    elif args.command == "website":
        print(WEBSITE)
    elif args.command == "github":
        print(GITHUB)
    elif args.command == "about":
        print("Suman M — Software developer\nInterests: full-stack development, AI, mobile apps and cloud engineering.\nPortfolio: " + WEBSITE)
    elif args.command == "skills":
        for category, skills in SKILLS.items():
            print(f"{category}: {skills}")
    elif args.command == "links":
        print(f"Portfolio: {WEBSITE}\nGitHub: {GITHUB}")
        for name, _, url in PROJECTS.values():
            if url:
                print(f"{name}: {url}")
    elif args.command == "version":
        print(f"Suman CLI {VERSION}")
    else:
        parser.print_help()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
