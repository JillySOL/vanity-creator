#!/usr/bin/env python3
"""
Solana Vanity Address Generator
Generates custom Solana wallet addresses that start and end with specific characters.
"""

import subprocess
import json
import os
import sys
import time
from pathlib import Path

def check_solana_cli():
    """Check if Solana CLI is installed and accessible."""
    try:
        result = subprocess.run(['solana', '--version'], 
                              capture_output=True, text=True, check=True)
        print(f"✅ Solana CLI found: {result.stdout.strip()}")
        return True
    except (subprocess.CalledProcessError, FileNotFoundError):
        print("❌ Solana CLI not found. Please install it first:")
        print("   Visit: https://docs.solana.com/cli/install-solana-cli-tools")
        return False

def validate_pattern(pattern):
    """Validate that the pattern contains only valid Base58 characters."""
    valid_chars = set('123456789ABCDEFGHJKLMNPQRSTUVWXYZabcdefghijkmnopqrstuvwxyz')
    invalid_chars = set(pattern) - valid_chars
    
    if invalid_chars:
        print(f"❌ Invalid characters in pattern: {invalid_chars}")
        print("   Valid characters: 1-9, A-Z, a-z (excluding 0, I, O, l)")
        return False
    
    if len(pattern) < 1 or len(pattern) > 10:
        print("❌ Pattern must be between 1-10 characters")
        return False
    
    return True

def generate_vanity_address(start_pattern, end_pattern):
    """Generate a vanity address using solana-keygen grind."""
    
    print(f"\n🔍 Searching for address starting with '{start_pattern}' and ending with '{end_pattern}'...")
    print("   This may take a few seconds to a few minutes depending on complexity...")
    
    # Build the command
    cmd = [
        'solana-keygen', 'grind',
        '--starts-and-ends-with', f'{start_pattern}:{end_pattern}:1',
        '--num-threads', '10'  # Use 10 threads for faster search
    ]
    
    try:
        # Start the process with unbuffered output
        process = subprocess.Popen(cmd, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, 
                                 text=True, bufsize=1, universal_newlines=True)
        
        # Monitor progress from combined stdout/stderr
        start_time = time.time()
        last_update = start_time
        
        while True:
            output = process.stdout.readline()
            if output == '' and process.poll() is not None:
                break
            
            if output:
                output = output.strip()
                # Show all output for debugging
                print(f"   {output}")
                
                # Check if we found a match
                if 'Wrote keypair to' in output:
                    print("✅ Vanity address found!")
                    break
        
        # Wait for completion
        stdout, stderr = process.communicate()
        
        if process.returncode == 0:
            return True
        else:
            print(f"❌ Error generating address: {stdout}")
            return False
            
    except KeyboardInterrupt:
        print("\n⏹️  Search cancelled by user")
        process.terminate()
        return False
    except Exception as e:
        print(f"❌ Error: {e}")
        return False

def find_generated_keypair(start_pattern):
    """Find the generated keypair file."""
    # Look for files that start with the pattern
    current_dir = Path('.')
    keypair_files = list(current_dir.glob(f'{start_pattern}*.json'))
    
    if not keypair_files:
        print("❌ Could not find generated keypair file")
        return None
    
    # Return the most recently modified file
    latest_file = max(keypair_files, key=lambda x: x.stat().st_mtime)
    return latest_file

def extract_address_and_key(keypair_file):
    """Extract the public address and private key from the keypair file."""
    try:
        with open(keypair_file, 'r') as f:
            keypair_data = json.load(f)
        
        # The file contains the private key as an array
        private_key = keypair_data
        
        # Generate public key from private key using solana-keygen
        cmd = ['solana-keygen', 'pubkey', str(keypair_file)]
        result = subprocess.run(cmd, capture_output=True, text=True, check=True)
        public_address = result.stdout.strip()
        
        return public_address, private_key
        
    except Exception as e:
        print(f"❌ Error reading keypair file: {e}")
        return None, None

def display_results(public_address, private_key, start_pattern, end_pattern):
    """Display the generated vanity address and private key."""
    print("\n" + "="*60)
    print("🎉 VANITY ADDRESS GENERATED SUCCESSFULLY!")
    print("="*60)
    print(f"📍 Public Address: {public_address}")
    print(f"🔑 Private Key: {private_key}")
    print(f"✅ Starts with: {start_pattern}")
    print(f"✅ Ends with: {end_pattern}")
    print("="*60)
    print("\n💡 To use this wallet:")
    print("   1. Copy the private key array above")
    print("   2. Import it into any Solana wallet that supports keypair import")
    print("   3. Keep your private key secure and never share it!")
    print("\n⚠️  WARNING: This is a real private key. Keep it safe!")

def main():
    """Main function to run the vanity address generator."""
    print("🚀 Solana Vanity Address Generator")
    print("="*40)
    
    # Check if Solana CLI is available
    if not check_solana_cli():
        sys.exit(1)
    
    print("\n📝 Enter your vanity address parameters:")
    
    # Get start pattern
    while True:
        start_pattern = input("Enter the pattern you want at the START (4 characters recommended): ").strip()
        if validate_pattern(start_pattern):
            break
    
    # Get end pattern
    while True:
        end_pattern = input("Enter the pattern you want at the END (4 characters recommended): ").strip()
        if validate_pattern(end_pattern):
            break
    
    print(f"\n🎯 Generating address starting with '{start_pattern}' and ending with '{end_pattern}'...")
    
    # Generate the vanity address
    if generate_vanity_address(start_pattern, end_pattern):
        # Find the generated keypair file
        keypair_file = find_generated_keypair(start_pattern)
        if keypair_file:
            print(f"📁 Found keypair file: {keypair_file}")
            
            # Extract address and private key
            public_address, private_key = extract_address_and_key(keypair_file)
            if public_address and private_key:
                # Display results
                display_results(public_address, private_key, start_pattern, end_pattern)
                
                # Ask if user wants to save to file
                save_choice = input("\n💾 Save results to a file? (y/n): ").lower().strip()
                if save_choice in ['y', 'yes']:
                    filename = f"vanity_address_{start_pattern}_{end_pattern}.txt"
                    with open(filename, 'w') as f:
                        f.write(f"Solana Vanity Address\n")
                        f.write(f"Generated: {time.strftime('%Y-%m-%d %H:%M:%S')}\n")
                        f.write(f"Starts with: {start_pattern}\n")
                        f.write(f"Ends with: {end_pattern}\n")
                        f.write(f"Public Address: {public_address}\n")
                        f.write(f"Private Key: {private_key}\n")
                    print(f"✅ Results saved to: {filename}")
            else:
                print("❌ Failed to extract address information")
        else:
            print("❌ Could not locate generated keypair file")
    else:
        print("❌ Failed to generate vanity address")

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\n👋 Goodbye!")
    except Exception as e:
        print(f"\n❌ Unexpected error: {e}")
        sys.exit(1)
