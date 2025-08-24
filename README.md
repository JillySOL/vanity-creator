# Solana Vanity Address Generator

A simple Python tool to generate custom Solana wallet addresses that start and end with specific characters of your choice.

## Features

- 🎯 **Custom Patterns**: Generate addresses that start AND end with your chosen characters
- ⚡ **Fast Generation**: Uses Solana CLI with multi-threading for quick results
- 🔑 **Private Key Output**: Get the private key ready for wallet import
- 💾 **Save Results**: Option to save generated addresses to text files
- ✅ **Validation**: Ensures your patterns use valid Base58 characters

## Prerequisites

1. **Python 3.6+** installed on your system
2. **Solana CLI tools** installed and accessible

### Installing Solana CLI

Visit: https://docs.solana.com/cli/install-solana-cli-tools

Or run these commands:
```bash
# Windows (PowerShell)
sh -c "$(curl -sSfL https://release.solana.com/v1.17.0/install)"

# macOS/Linux
curl --proto '=https' --tlsv1.2 -sSf https://release.solana.com/v1.17.0/install | sh
```

## Usage

### Option 1: Run with Python directly
```bash
python vanity_generator.py
```

### Option 2: Run with batch file (Windows)
Double-click `run_vanity_generator.bat`

### Option 3: Run with PowerShell (Windows - recommended)
Right-click `run_vanity_generator.ps1` and select "Run with PowerShell"

### Option 4: Run with shell script (macOS/Linux)
```bash
chmod +x vanity_generator.py
./vanity_generator.py
```

## How It Works

1. **Enter Patterns**: Specify what you want at the start and end of your address
2. **Generate**: The tool searches for matching addresses using Solana's grind function
3. **Get Results**: Receive your public address and private key
4. **Save**: Optionally save results to a text file

## Example

```
🚀 Solana Vanity Address Generator
========================================

📝 Enter your vanity address parameters:
Enter the pattern you want at the START (4 characters recommended): DUST
Enter the pattern you want at the END (4 characters recommended): NODE

🎯 Generating address starting with 'DUST' and ending with 'NODE'...

🔍 Searching for address starting with 'DUST' and ending with 'NODE'...
   This may take a few seconds to a few minutes depending on complexity...
   Searched 1000000 keypairs in 1s. 0 matches found.
   Searched 2000000 keypairs in 3s. 0 matches found.
✅ Vanity address found!

============================================================
🎉 VANITY ADDRESS GENERATED SUCCESSFULLY!
============================================================
📍 Public Address: DUSTawucrTsGU8hcqRdHDCbuYhCPADMLM2VcCb8VnFnQ
🔑 Private Key: [123, 45, 67, ...]
✅ Starts with: DUST
✅ Ends with: NODE
============================================================
```

## Pattern Guidelines

- **Length**: 1-10 characters recommended (4 is a good balance)
- **Characters**: Use Base58 characters (1-9, A-Z, a-z, excluding 0, I, O, l)
- **Complexity**: Longer patterns = longer generation time
- **Case**: Patterns are case-sensitive for exact matching

## Time Estimates

- **4 characters start + 4 characters end**: Usually 10 seconds to 2 minutes
- **6 characters start + 6 characters end**: Could take 5-30 minutes
- **8+ characters**: May take hours or days

## Security Notes

⚠️ **IMPORTANT**: 
- Generated private keys are real and functional
- Keep them secure and never share
- The tool saves keypair files locally - delete them after use
- Consider using a dedicated computer for generation

## Troubleshooting

### "Solana CLI not found"
- Install Solana CLI tools first
- Ensure `solana` command is in your PATH

### "Python was not found" (Windows)
- Try running `run_vanity_generator.ps1` with PowerShell instead
- Ensure Python is installed and added to PATH
- Try running manually: `python vanity_generator.py` or `py vanity_generator.py`
- Check if Python is in Microsoft Store and install from there

### "Invalid characters in pattern"
- Use only Base58 characters: 1-9, A-Z, a-z
- Avoid: 0, I, O, l

### Generation takes too long
- Try shorter patterns (2-4 characters)
- Use fewer characters in start/end patterns
- Cancel with Ctrl+C and try different patterns

## License

This tool is provided as-is for educational purposes. Use at your own risk.
