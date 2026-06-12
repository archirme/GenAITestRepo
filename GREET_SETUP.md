# Custom /greet Command Setup Guide

## Overview

This guide shows you how to set up a custom `/greet` command in Claude Code that greets you with personalized messages and project context every time it's invoked.

## What You Get

When you use `/greet`, you'll see:
- ✅ Time-appropriate greeting (morning, afternoon, evening)
- ✅ Current project status
- ✅ Git branch and commit information
- ✅ Project achievements summary
- ✅ Current date and time
- ✅ Quick tips and commands
- ✅ Motivational message

## Installation

### Step 1: Files Already Created

The greet skill has been created in:
```
.claude/skills/greet/
├── SKILL.md          # Skill definition
└── greet.py          # Python implementation
```

### Step 2: Using in Claude Chat

Once the skill is properly registered, use it in Claude Chat:
```
/greet
```

### Step 3: Using in Claude CLI

Use it from the command line:
```
claude /greet
```

Or run the script directly:
```
python3 .claude/skills/greet/greet.py
```

## File Structure

```
.claude/
├── skills/
│   └── greet/
│       ├── SKILL.md              # Skill metadata
│       ├── greet.py              # Main implementation
│       └── README.md             # This file
├── settings.json                 # Claude Code settings
└── settings.local.json           # Local overrides
```

## Customizing the Greeting

### Edit the Message

Open `.claude/skills/greet/greet.py` and modify the `get_greeting_message()` function:

```python
def get_greeting_message():
    # Customize this section
    greeting = "🌅 Good morning"  # Change greeting
    message = f"""
    # Your custom message here
    """
    return message
```

### Add Custom Information

Modify `get_project_info()` to include more project details:

```python
def get_project_info():
    info = {
        "name": "Your Project Name",
        "description": "Your project description",
        "status": "✅ Status here",
        # Add more fields
    }
    return info
```

## Examples

### Basic Usage
```bash
/greet
```

### Expected Output
```
╔════════════════════════════════════════════════════════════════════╗
║                    🌅 GOOD MORNING!                              ║
╚════════════════════════════════════════════════════════════════════╝

👋 Welcome back to GenAI Event Dashboard!

📊 PROJECT STATUS:
  Project: GenAI Event Dashboard
  Status: ✅ Project Complete - PR #2 Created
  Branch: feature/add-unit-tests
  Total Commits: 8

... (more details)
```

## Features

### Intelligent Time-Based Greetings

- Before noon: 🌅 Good morning
- Noon to 6pm: ☀️ Good afternoon
- After 6pm: 🌙 Good evening

### Project Information

Automatically fetches:
- Current git branch
- Total commit count
- Project name and status
- Achievements summary

### Quick Commands

Displays helpful commands for:
- Running tests
- Starting the application
- Checking code coverage
- Viewing pull requests

## Troubleshooting

### Command Not Found

If `/greet` is not recognized:
1. Make sure you're in the correct directory
2. Verify `.claude/skills/greet/` exists
3. Check that `SKILL.md` is properly formatted
4. Try restarting Claude Code

### Script Not Running

If the Python script fails:
```bash
# Check Python is installed
python3 --version

# Run directly
cd .claude/skills/greet
python3 greet.py
```

### Git Information Not Showing

If project info is incomplete:
1. Ensure git repository is properly initialized
2. Check git is installed: `git --version`
3. Verify you're in the repository root

## Advanced Customization

### Add Project Metrics

```python
def get_project_metrics():
    """Get test coverage, code stats, etc."""
    metrics = {
        "test_coverage": "96%",
        "total_tests": "34",
        "passing_tests": "34",
    }
    return metrics
```

### Dynamic Messages

```python
def get_dynamic_message():
    """Change message based on conditions"""
    if is_friday():
        return "🎉 Happy Friday! "
    elif has_pending_prs():
        return "📋 You have pending pull requests!"
    else:
        return "✨ Good day to code!"
```

### Integration with Git Hooks

You can call this greeting in git hooks:
```bash
# In .git/hooks/post-checkout
python3 .claude/skills/greet/greet.py
```

## Features Summary

| Feature | Status |
|---------|--------|
| Time-based greetings | ✅ |
| Project status | ✅ |
| Git information | ✅ |
| Achievement tracking | ✅ |
| Quick tips | ✅ |
| Motivational messages | ✅ |
| Customizable | ✅ |
| Cross-platform | ✅ |

## Next Steps

1. **Test it**: Run `/greet` in Claude Chat
2. **Customize it**: Edit `greet.py` with your preferences
3. **Share it**: Add this skill to your team's Claude Code setup
4. **Extend it**: Add more project information and metrics

## Support

For issues or questions:
1. Check this guide's Troubleshooting section
2. Review the SKILL.md file
3. Examine greet.py for implementation details

---

**Happy Greeting!** 🎉

Your `/greet` skill is now ready to use!
