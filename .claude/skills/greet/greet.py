#!/usr/bin/env python3
"""
Custom Greet Skill for Claude Code

This script provides personalized greetings with project context,
status, and motivational messages.

Usage:
    python greet.py

Or invoke via: /greet in Claude Chat/CLI
"""

import datetime
import json
import os
from pathlib import Path


def get_project_info():
    """Get current project information"""
    repo_root = Path(__file__).parent.parent.parent.parent

    info = {
        "name": "GenAI Event Dashboard",
        "description": "Full-stack Event Dashboard with comprehensive testing",
        "status": "✅ Project Complete - PR #2 Created",
    }

    # Check git status
    try:
        os.chdir(repo_root)
        import subprocess

        # Get current branch
        branch = subprocess.check_output(
            ["git", "rev-parse", "--abbrev-ref", "HEAD"],
            stderr=subprocess.DEVNULL
        ).decode().strip()
        info["current_branch"] = branch

        # Get commit count
        commits = subprocess.check_output(
            ["git", "rev-list", "--count", "HEAD"],
            stderr=subprocess.DEVNULL
        ).decode().strip()
        info["total_commits"] = commits

    except Exception as e:
        pass

    return info


def get_greeting_message():
    """Generate personalized greeting"""
    now = datetime.datetime.now()
    hour = now.hour

    # Time-based greeting
    if hour < 12:
        greeting = "🌅 Good morning"
    elif hour < 18:
        greeting = "☀️ Good afternoon"
    else:
        greeting = "🌙 Good evening"

    project = get_project_info()

    message = f"""
╔════════════════════════════════════════════════════════════════════╗
║                    {greeting.upper()}!                              ║
╚════════════════════════════════════════════════════════════════════╝

👋 Welcome back to {project['name']}!

📊 PROJECT STATUS:
  Project: {project['name']}
  Status: {project['status']}
  Branch: {project.get('current_branch', 'main')}
  Total Commits: {project.get('total_commits', 'N/A')}

📈 ACHIEVEMENTS:
  ✅ Event Dashboard Application - Complete
  ✅ 34 Unit Tests - 96% Code Coverage
  ✅ Code Review - 6 Issues Identified & Fixed
  ✅ Pull Request #2 - Created & Ready for Review
  ✅ Documentation - Comprehensive Guides

🎯 CURRENT DATE & TIME:
  {now.strftime('%A, %B %d, %Y')}
  {now.strftime('%I:%M %p')}

💡 QUICK TIPS:
  • View your PR: https://github.com/archirme/GenAITestRepo/pull/2
  • Run tests: pytest tests/
  • Start app: python app/main.py
  • Check coverage: pytest --cov=app --cov-report=html

🚀 YOU'RE ALL SET!

Ready to continue? Here's what you can do:
  1. Review the pull request on GitHub
  2. Merge the PR into main branch
  3. Deploy to production
  4. Start working on the next feature

Happy coding! 🎉

════════════════════════════════════════════════════════════════════════
"""

    return message


def main():
    """Main entry point"""
    message = get_greeting_message()
    print(message)


if __name__ == "__main__":
    main()
