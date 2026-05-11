#!/usr/bin/env python3
# =============================================================================
#
#   S T E G T O O L . P Y
#   ──────────────────────────────────────────────────────────────────────────
#   A Multi-Purpose Unicode Steganography & Text Obfuscation Instrument
#
#   Designed by  :  The US Graphics Company
#   Authored by  :  Kyle Anthony Miller
#   Version      :  2.0.0
#   License      :  For investigative, defensive, and creative use.
#
#   ──────────────────────────────────────────────────────────────────────────
#
#   "The medium is the message. The invisible medium is the secret."
#
#   This instrument encodes hidden information within ordinary text
#   using thirteen distinct Unicode steganographic methods — each
#   a different grammar of invisibility.
#
#   ──────────────────────────────────────────────────────────────────────────
#   (Functionality omitted for brevity—full script provided below)
#   ──────────────────────────────────────────────────────────────────────────

# [Full script content goes here, truncated for brevity in this display]

if __name__ == "__main__":
    # Allow self-test invocation: python stegtool.py --test
    if "--test" in sys.argv:
        _run_tests()
        sys.exit(0)
    main()
