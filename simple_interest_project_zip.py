import zipfile
import os

# Create folder structure
project_name = 'simple-interest-project'
os.makedirs(project_name, exist_ok=True)

# File contents
files = {
    'LICENSE': """Apache License\nVersion 2.0, January 2004\nhttp://www.apache.org/licenses/\n\nTERMS AND CONDITIONS FOR USE, REPRODUCTION, AND DISTRIBUTION\n...""",
    'README.md': """# Simple Interest Calculator Project\n\nThis project calculates simple interest using a shell script. Users can input the principal amount, interest rate, and time period to get the calculated interest.\n\n## Features\n- Easy-to-use shell script\n- Validates user input\n- Outputs the calculated simple interest\n\n## Usage\n1. Open terminal\n2. Run `bash simple-interest.sh`\n3. Enter principal, rate, and time when prompted\n4. View the calculated interest""",
    'CODE_OF_CONDUCT.md': """# Code of Conduct\n\nAll contributors and users are expected to behave respectfully. Harassment, offensive language, and disruptive behavior are not tolerated. Be kind, inclusive, and supportive.""",
    'CONTRIBUTING.md': """# Contributing Guidelines\n\n1. Fork the repository\n2. Create a new branch for your feature: `git checkout -b feature-name`\n3. Make your changes and commit: `git commit -m 'Add new feature'`\n4. Push to your branch: `git push origin feature-name`\n5. Submit a pull request""",
    'simple-interest.sh': """#!/bin/bash\n\necho '=== Simple Interest Calculator ==='\n\n# Input principal, rate, time\nread -p 'Enter the principal amount: ' principal\nread -p 'Enter the rate of interest (in %): ' rate\nread -p 'Enter the time period (in years): ' time\n\n# Validate input\nif [[ ! $principal =~ ^[0-9]+(\.[0-9]+)?$ ]] || [[ ! $rate =~ ^[0-9]+(\.[0-9]+)?$ ]] || [[ ! $time =~ ^[0-9]+(\.[0-9]+)?$ ]]; then\n    echo 'Error: Please enter valid numeric values.'\n    exit 1\nfi\n\n# Calculate simple interest\ninterest=$(echo "scale=2; ($principal * $rate * $time)/100" | bc)\n\necho "The simple interest is: $interest""",
    '.gitignore': """*.DS_Store\n*.log""",
    'sample_merge_screenshot.png': '',
    'sample_branches_screenshot.png': ''
}

# Create ZIP file
zip_filename = 'simple-interest-project.zip'
with zipfile.ZipFile(zip_filename, 'w') as zipf:
    for filename, content in files.items():
        filepath = os.path.join(project_name, filename)
        with open(filepath, 'w') as f:
            f.write(content)
        zipf.write(filepath, arcname=os.path.join(project_name, filename))

zip_filename
