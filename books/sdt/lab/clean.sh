#!/bin/bash
# normalise node test output: strip colours, round durations
sed 's/\x1b\[[0-9;]*m//g' | grep -v "^$" | perl -pe 's/\((\d+\.\d+)ms\)/sprintf("(%.1f ms)",$1)/ge; s/duration_ms (\d+\.\d+)/sprintf("duration_ms %.0f",$1)/ge' | grep -v "ℹ suites\|ℹ cancelled\|ℹ skipped\|ℹ todo"
