### DHCP Device Scanner Release Notes

## Version Control Format
Version Rules [vW.X.Y.Z] - "GitHub Push Name" W (Major Release) - Major Milestones and Version Releases. X (Major Change) - Major System Changes and Additions. Y (Minor Change) - Feature Implementation. Z (Patch) - Minor Tweaks/Bug Fixes/Feature Improvements.

Added - New features and additions to the project.
Changes - Altered/Updated/Removed features and changes made to the project.
Next Steps - Features and changes to be made in the following releases.
Issues - Any bugs or issues with the code encountered. 
Bug Fixes - Any issues from previous releases that have been fixed.

## Releases

[v0.0.0.0] - "Initial Release"
Date: 19/10/2026

# Added:
- Initial File Setup and structure.
- Github Integration

[v0.0.0.1] - "Demo"
Date: 10/12/2026

# Added:
- Demo upload for GNS3 testing.

[v0.0.1.0] - "Creating Allow List"
Date: --/--/----

# Added:
- Use of scapy to sniff the network interface for DHCP packets
- Storing the packets within a .json log file
- Created basic project documentation (README.md, Release Notes.md)
- Created the requirements.txt file for easy pip installing required libraries.

# Changes:
- Updated .gitignore to include the incomplete documentation files being used for development aswell as the source code files not coded.
- Updated README.md to include more detailed project overview.

# Next Steps:
- Creation of the file that sends out DHCP requests to retrieve the packets rather than relying on passive sniffing.
- The algorithm to read the log file and decipher the results to see whether the response was legitimate or 'poisoned'

# Issues:

# Bug Fixes: