# FbTerm + Textual Color Integration Guide

## The Problem

Textual outputs **standard xterm/ANSI escape sequences** for colors. However, FbTerm uses **private escape sequences** for its 256-color mode that are incompatible with standard sequences.

### Standard xterm 256-color (DOES NOT WORK in FbTerm)
```
ESC [ 38 ; 5 ; n m    # Set foreground to color n
ESC [ 48 ; 5 ; n m    # Set background to color n
```

### FbTerm Private Sequences (REQUIRED)
```
ESC [ 1 ; n }         # Set foreground to color n
ESC [ 2 ; n }         # Set background to color n
ESC [ 3 ; n ; r ; g ; b }  # Redefine color n to RGB
```

---

## Solution Options

### Option 1: Pre-define Color Palette (RECOMMENDED)

Before launching the TUI, redefine the 256-color palette colors to match Tokyo Night:

```bash
#!/bin/bash
# Set Tokyo Night palette before launching app

# Background colors
printf '\e[3;234;26;27;38}'      # #1a1b26 - background
printf '\e[3;236;36;40;59}'      # #24283b - surface

# Foreground 
printf '\e[3;146;169;177;214}'   # #a9b1d6 - foreground
printf '\e[3;60;86;95;137}'      # #565f89 - comment gray

# Primary colors
printf '\e[3;75;122;162;247}'    # #7aa2f7 - primary blue
printf '\e[3;141;187;154;247}'   # #bb9af7 - secondary purple
printf '\e[3;117;125;207;255}'   # #7dcfff - accent cyan

# Semantic colors
printf '\e[3;149;158;206;106}'   # #9ece6a - success green
printf '\e[3;179;224;175;104}'   # #e0af68 - warning yellow
printf '\e[3;204;247;118;142}'   # #f7768e - error red

export TERM=fbterm
exec fbterm -- python3 /app/baseline.py
```

### Option 2: Modify Textual's Color Output

Patch Textual to output FbTerm's private escape sequences instead of standard xterm sequences.

### Option 3: Accept 16-Color Limitation

Use only the basic 16 ANSI colors which work on both xterm and FbTerm.

---

## Recommended Tokyo Night to 256-Color Mapping

| Element | Tokyo Night Hex | Best 256-Color Index |
|---------|-----------------|---------------------|
| Background | #1a1b26 | 234 |
| Surface | #24283b | 236 |
| Foreground | #a9b1d6 | 146 |
| Comment | #565f89 | 60 |
| Primary Blue | #7aa2f7 | 75 |
| Secondary Purple | #bb9af7 | 141 |
| Accent Cyan | #7dcfff | 117 |
| Success Green | #9ece6a | 149 |
| Warning Yellow | #e0af68 | 179 |
| Error Red | #f7768e | 204 |

---

## Implementation for BASELINE_OS

Update the init script to set the color palette before launching:

```bash
# In /init script, before launching fbterm:

# Redefine color palette to Tokyo Night
setup_tokyo_night_palette() {
    # Background tones
    printf '\e[3;234;26;27;38}'      # background
    printf '\e[3;235;30;32;46}'      # bg variation
    printf '\e[3;236;36;40;59}'      # surface
    printf '\e[3;237;42;46;68}'      # surface bright
    
    # Foreground tones
    printf '\e[3;146;169;177;214}'   # foreground
    printf '\e[3;60;86;95;137}'      # muted/comment
    
    # Accent colors
    printf '\e[3;75;122;162;247}'    # blue (primary)
    printf '\e[3;141;187;154;247}'   # purple (secondary)
    printf '\e[3;117;125;207;255}'   # cyan (accent)
    printf '\e[3;149;158;206;106}'   # green (success)
    printf '\e[3;179;224;175;104}'   # yellow (warning)
    printf '\e[3;204;247;118;142}'   # red (error)
}

setup_tokyo_night_palette
export TERM=fbterm
/bin/fbterm -- /opt/python/bin/python3 /app/baseline.py
```

---

## Testing Color Support

Run this test inside FbTerm to verify 256-color support:

```bash
# Test if 256 colors work
for i in {0..255}; do
    printf "\e[1;${i}}%03d " $i
    [ $(( (i+1) % 16 )) -eq 0 ] && echo
done
printf "\e[1;7}"  # Reset to default
```

---

## Terminfo Note

FbTerm includes a terminfo entry. If colors aren't working:

```bash
# Check if fbterm terminfo is installed
infocmp fbterm

# If not found, you may need to compile and install it from source
# or copy the terminfo file to ~/.terminfo/f/fbterm
```
