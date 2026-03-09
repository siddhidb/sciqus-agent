const axios = require('axios');
const fs = require('fs');
const path = require('path');

const url = process.argv[2];

if (!url) {
  console.log(JSON.stringify({ error: "URL missing" }));
  process.exit(0);
}

// Load Wappalyzer technology definitions (local copy)
const techFile = path.join(__dirname, 'technologies.json');

if (!fs.existsSync(techFile)) {
  console.log(JSON.stringify({ error: "technologies.json missing" }));
  process.exit(0);
}

const technologies = JSON.parse(fs.readFileSync(techFile, 'utf8'));

(async () => {
  try {
    const res = await axios.get(url, { timeout: 15000 });
    const html = res.data.toLowerCase();

    const detected = [];

    for (const [name, tech] of Object.entries(technologies)) {
      if (!tech.html) continue;

      for (const pattern of tech.html) {
        const regex = new RegExp(pattern, 'i');
        if (regex.test(html)) {
          detected.push({
            name,
            category: (tech.categories || []).join(', ') || 'Technology',
            confidence: 100,
            version: null
          });
          break;
        }
      }
    }

    console.log(JSON.stringify({ technologies: detected }));
  } catch (err) {
    console.log(JSON.stringify({ error: err.message }));
  }
})();
