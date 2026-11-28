#!/bin/bash
# Opens the Social Performance Reviewer in your default browser.
# Nothing to install. Keep this file in the same folder as the .html file.
cd "$(dirname "$0")" || exit 1
open "social-performance-reviewer.html"
