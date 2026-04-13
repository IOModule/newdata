# NewData Collector

A simple terminal-based tool for capturing large amounts of text or code snippets locally with automatic date-stamping and color-coded viewing.

## Features
- **Prompt-driven input**: Just run `newdata` and paste your content.
- **Code detection**: Automatically identifies if the input is code or simple text.
- **Color-coded viewer**: Run `viewdata` to see your history with highlighted headers and labels.
- **Single-file storage**: All data is saved to `~/newdata_vault.txt` on your local machine.

## Installation

1. Download the script:
   ```bash
   curl -O https://raw.githubusercontent.com/IOModule/newdata/main/newdata.py
   ```

2. Make it executable:
   ```bash
   chmod +x newdata.py
   ```

3. Add aliases to your `~/.zshrc` (or `~/.bashrc`):
   ```bash
   echo 'alias newdata="/path/to/newdata.py"' >> ~/.zshrc
   echo 'alias viewdata="/path/to/newdata.py --view"' >> ~/.zshrc
   source ~/.zshrc
   ```

## Usage
- Type \`newdata\` to save content. Press \`Ctrl+D\` on a new line to finish.
- Type \`viewdata\` to see your history.
