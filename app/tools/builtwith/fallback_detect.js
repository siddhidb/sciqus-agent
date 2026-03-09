// // // // const axios = require("axios");
// // // // const cheerio = require("cheerio");
// // // // const fs = require("fs");
// // // // const path = require("path");

// // // // const url = process.argv[2];
// // // // if (!url) {
// // // //   console.log(JSON.stringify({ error: "URL missing" }));
// // // //   process.exit(0);
// // // // }

// // // // const signatures = JSON.parse(
// // // //   fs.readFileSync(path.join(__dirname, "tech_signatures.json"), "utf-8")
// // // // );

// // // // (async () => {
// // // //   try {
// // // //     const res = await axios.get(url, {
// // // //       timeout: 15000,
// // // //       headers: { "User-Agent": "Mozilla/5.0" }
// // // //     });

// // // //     const html = res.data;
// // // //     const headers = res.headers;
// // // //     const cookies = headers["set-cookie"] || [];

// // // //     const $ = cheerio.load(html);
// // // //     const scripts = $("script[src]")
// // // //       .map((_, el) => $(el).attr("src"))
// // // //       .get()
// // // //       .join(" ");

// // // //     const meta = html.toLowerCase();

// // // //     const results = [];

// // // //     for (const [name, rules] of Object.entries(signatures)) {
// // // //       let matched = false;

// // // //       if (rules.scripts && rules.scripts.some(s => scripts.includes(s))) matched = true;
// // // //       if (rules.meta && rules.meta.some(m => meta.includes(m))) matched = true;
// // // //       if (rules.headers && rules.headers.some(h => headers[h])) matched = true;
// // // //       if (rules.cookies && rules.cookies.some(c => cookies.join(" ").includes(c))) matched = true;

// // // //       if (matched) {
// // // //         results.push({
// // // //           name,
// // // //           category: rules.category || "Technology",
// // // //           confidence: rules.confidence || 60,
// // // //           website: url
// // // //         });
// // // //       }
// // // //     }

// // // //     console.log(JSON.stringify({ technologies: results }));
// // // //   } catch (err) {
// // // //     console.log(JSON.stringify({ error: err.message }));
// // // //   }
// // // // })();
// // // /**
// // //  * fallback_detect.js
// // //  * Free tech stack detector (NO API, NO Wappalyzer)
// // //  * Works for enterprise sites (Infosys, Accenture, etc.)
// // //  */

// // // const axios = require("axios");
// // // const https = require("https");
// // // const cheerio = require("cheerio");
// // // const { URL } = require("url");

// // // // ---- HTTPS AGENT (fixes SSL issues like Infosys) ----
// // // const httpsAgent = new https.Agent({
// // //   rejectUnauthorized: false
// // // });

// // // // ---- INPUT ----
// // // const targetUrl = process.argv[2];

// // // if (!targetUrl) {
// // //   console.log(JSON.stringify({ error: "URL missing" }));
// // //   process.exit(0);
// // // }

// // // // ---- TECH SIGNATURES ----
// // // const TECH_RULES = [
// // //   {
// // //     name: "WordPress",
// // //     category: "CMS",
// // //     html: [/wp-content/i, /wp-includes/i]
// // //   },
// // //   {
// // //     name: "Drupal",
// // //     category: "CMS",
// // //     html: [/drupal-settings-json/i]
// // //   },
// // //   {
// // //     name: "Google Analytics",
// // //     category: "Analytics",
// // //     js: [/gtag\(/i, /google-analytics\.com/i]
// // //   },
// // //   {
// // //     name: "Google Tag Manager",
// // //     category: "Analytics",
// // //     js: [/googletagmanager\.com/i]
// // //   },
// // //   {
// // //     name: "Cloudflare",
// // //     category: "CDN",
// // //     headers: ["cf-ray", "cf-cache-status"]
// // //   },
// // //   {
// // //     name: "AWS",
// // //     category: "Cloud",
// // //     headers: ["x-amz-request-id", "x-amz-id-2"]
// // //   },
// // //   {
// // //     name: "Azure",
// // //     category: "Cloud",
// // //     headers: ["x-azure-ref"]
// // //   },
// // //   {
// // //     name: "React",
// // //     category: "Frontend",
// // //     js: [/__REACT_DEVTOOLS_GLOBAL_HOOK__/i]
// // //   },
// // //   {
// // //     name: "jQuery",
// // //     category: "Frontend",
// // //     js: [/jquery/i]
// // //   }
// // // ];

// // // // ---- MAIN ----
// // // (async () => {
// // //   try {
// // //     console.log(`[DEBUG] Fetching ${targetUrl}`);

// // //     const res = await axios.get(targetUrl, {
// // //       httpsAgent,
// // //       timeout: 25000,
// // //       headers: {
// // //         "User-Agent":
// // //           "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/120 Safari/537.36"
// // //       }
// // //     });

// // //     const html = res.data || "";
// // //     const headers = res.headers || {};
// // //     const $ = cheerio.load(html);

// // //     const found = [];

// // //     for (const rule of TECH_RULES) {
// // //       let detected = false;

// // //       // HTML patterns
// // //       if (rule.html) {
// // //         detected = rule.html.some(r => r.test(html));
// // //       }

// // //       // JS patterns
// // //       if (!detected && rule.js) {
// // //         detected = rule.js.some(r => r.test(html));
// // //       }

// // //       // Headers
// // //       if (!detected && rule.headers) {
// // //         detected = rule.headers.some(h => headers[h.toLowerCase()]);
// // //       }

// // //       if (detected) {
// // //         found.push({
// // //           name: rule.name,
// // //           category: rule.category,
// // //           confidence: 80,
// // //           version: null,
// // //           website: targetUrl
// // //         });
// // //       }
// // //     }

// // //     console.log(
// // //       JSON.stringify(
// // //         {
// // //           technologies: found
// // //         },
// // //         null,
// // //         2
// // //       )
// // //     );
// // //   } catch (err) {
// // //     console.log(
// // //       JSON.stringify({
// // //         error: err.message
// // //       })
// // //     );
// // //   }
// // // })();
// // /**
// //  * fallback_detect.js
// //  * ---------------------------------------
// //  * Free Tech Stack Detector (NO API)
// //  * Uses:
// //  *  - axios
// //  *  - cheerio
// //  * Works for:
// //  *  - WordPress
// //  *  - CMS / Analytics
// //  *  - CDN / Cloud headers
// //  * ---------------------------------------
// //  */

// // const axios = require("axios");
// // const https = require("https");
// // const cheerio = require("cheerio");

// // // ---------- INPUT ----------
// // const targetUrl = process.argv[2];

// // if (!targetUrl) {
// //   console.log(JSON.stringify({ error: "URL missing" }));
// //   process.exit(0);
// // }

// // // ---------- HTTPS AGENT (fix SSL issues) ----------
// // const httpsAgent = new https.Agent({
// //   rejectUnauthorized: false
// // });

// // // ---------- TECH SIGNATURES ----------
// // const TECH_RULES = [
// //   {
// //     name: "WordPress",
// //     category: "CMS",
// //     html: [/wp-content/i, /wp-includes/i]
// //   },
// //   {
// //     name: "Drupal",
// //     category: "CMS",
// //     html: [/drupal-settings-json/i]
// //   },
// //   {
// //     name: "Joomla",
// //     category: "CMS",
// //     html: [/joomla!/i]
// //   },
// //   {
// //     name: "Google Analytics",
// //     category: "Analytics",
// //     js: [/gtag\(/i, /google-analytics\.com/i]
// //   },
// //   {
// //     name: "Google Tag Manager",
// //     category: "Analytics",
// //     js: [/googletagmanager\.com/i]
// //   },
// //   {
// //     name: "Cloudflare",
// //     category: "CDN",
// //     headers: ["cf-ray", "cf-cache-status"]
// //   },
// //   {
// //     name: "Akamai",
// //     category: "CDN",
// //     headers: ["akamai-origin-hop", "akamai-cache-status"]
// //   },
// //   {
// //     name: "AWS",
// //     category: "Cloud",
// //     headers: ["x-amz-request-id", "x-amz-id-2"]
// //   },
// //   {
// //     name: "Azure",
// //     category: "Cloud",
// //     headers: ["x-azure-ref"]
// //   },
// //   {
// //     name: "React",
// //     category: "Frontend",
// //     js: [/__REACT_DEVTOOLS_GLOBAL_HOOK__/i]
// //   },
// //   {
// //     name: "jQuery",
// //     category: "Frontend",
// //     js: [/jquery/i]
// //   }
// // ];

// // // ---------- MAIN ----------
// // (async () => {
// //   try {
// //     console.log(`[DEBUG] Fetching ${targetUrl}`);

// //     const res = await axios.get(targetUrl, {
// //       httpsAgent,
// //       timeout: 30000,
// //       validateStatus: () => true,
// //       headers: {
// //         "User-Agent":
// //           "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/120 Safari/537.36",
// //         "Accept":
// //           "text/html,application/xhtml+xml,application/xml;q=0.9,image/webp,*/*;q=0.8",
// //         "Accept-Language": "en-US,en;q=0.9",
// //         "Connection": "keep-alive"
// //       }
// //     });

// //     if (res.status === 403) {
// //       console.log(
// //         JSON.stringify({
// //           error: "Blocked by WAF (403). Use browser-based detection."
// //         })
// //       );
// //       return;
// //     }

// //     const html = res.data || "";
// //     const headers = res.headers || {};
// //     const $ = cheerio.load(html);

// //     const found = [];

// //     for (const rule of TECH_RULES) {
// //       let detected = false;

// //       // HTML match
// //       if (rule.html) {
// //         detected = rule.html.some(r => r.test(html));
// //       }

// //       // JS match
// //       if (!detected && rule.js) {
// //         detected = rule.js.some(r => r.test(html));
// //       }

// //       // Header match
// //       if (!detected && rule.headers) {
// //         detected = rule.headers.some(h => headers[h.toLowerCase()]);
// //       }

// //       if (detected) {
// //         found.push({
// //           name: rule.name,
// //           category: rule.category,
// //           confidence: 80,
// //           version: null,
// //           website: targetUrl
// //         });
// //       }
// //     }

// //     console.log(
// //       JSON.stringify(
// //         {
// //           technologies: found
// //         },
// //         null,
// //         2
// //       )
// //     );
// //   } catch (err) {
// //     console.log(
// //       JSON.stringify({
// //         error: err.message
// //       })
// //     );
// //   }
// // })();
// /**
//  * fallback_detect.js
//  * Advanced FREE tech stack detector
//  * No API • No browser • Works behind WAF
//  */

// const axios = require("axios");
// const https = require("https");
// const cheerio = require("cheerio");

// // ---------------- HTTPS FIX (Infosys / Enterprise SSL) ----------------
// const httpsAgent = new https.Agent({
//   rejectUnauthorized: false
// });

// // ---------------- INPUT ----------------
// const targetUrl = process.argv[2];
// if (!targetUrl) {
//   console.log(JSON.stringify({ error: "URL missing" }));
//   process.exit(0);
// }

// // ---------------- TECHNOLOGY RULES ----------------
// const TECH_RULES = [

//   // ===== CMS =====
//   { name: "WordPress", category: "CMS", html: [/wp-content/i, /wp-includes/i] },
//   { name: "Drupal", category: "CMS", html: [/drupal-settings-json/i] },
//   { name: "Joomla", category: "CMS", html: [/joomla/i] },

//   // ===== FRONTEND =====
//   { name: "React", category: "Frontend", js: [/__REACT_DEVTOOLS_GLOBAL_HOOK__/i] },
//   { name: "Angular", category: "Frontend", js: [/ng-version/i] },
//   { name: "Vue.js", category: "Frontend", js: [/__VUE_DEVTOOLS_GLOBAL_HOOK__/i] },
//   { name: "jQuery", category: "Frontend", js: [/jquery/i] },
//   { name: "Bootstrap", category: "Frontend", html: [/bootstrap/i] },

//   // ===== BACKEND =====
//   { name: "Node.js", category: "Backend", headers: ["x-powered-by"] },
//   { name: "Java", category: "Backend", headers: ["x-application-context"] },
//   { name: "Spring Boot", category: "Backend", headers: ["x-spring"] },
//   { name: "ASP.NET", category: "Backend", headers: ["x-aspnet-version"] },
//   { name: "PHP", category: "Backend", headers: ["x-powered-by"] },

//   // ===== CLOUD =====
//   { name: "AWS", category: "Cloud", headers: ["x-amz-request-id", "x-amz-id-2"] },
//   { name: "Azure", category: "Cloud", headers: ["x-azure-ref"] },
//   { name: "Google Cloud", category: "Cloud", headers: ["x-goog-generation"] },

//   // ===== CDN / WAF =====
//   { name: "Cloudflare", category: "CDN", headers: ["cf-ray", "cf-cache-status"] },
//   { name: "Akamai", category: "CDN", headers: ["akamai-origin-hop", "x-akamai"] },
//   { name: "Fastly", category: "CDN", headers: ["x-served-by"] },

//   // ===== ANALYTICS =====
//   { name: "Google Analytics", category: "Analytics", js: [/google-analytics\.com/i, /gtag\(/i] },
//   { name: "Google Tag Manager", category: "Analytics", js: [/googletagmanager\.com/i] },
//   { name: "Hotjar", category: "Analytics", js: [/hotjar/i] },
//   { name: "Mixpanel", category: "Analytics", js: [/mixpanel/i] },

//   // ===== DEVOPS / MONITORING =====
//   { name: "New Relic", category: "Monitoring", js: [/newrelic/i] },
//   { name: "Datadog", category: "Monitoring", js: [/datadog/i] },
//   { name: "Sentry", category: "Monitoring", js: [/sentry/i] },

//   // ===== SECURITY =====
//   { name: "reCAPTCHA", category: "Security", js: [/recaptcha/i] },
//   { name: "Cloudflare Bot Management", category: "Security", headers: ["cf-bm"] },

//   // ===== PAYMENTS =====
//   { name: "Stripe", category: "Payments", js: [/stripe/i] },
//   { name: "Razorpay", category: "Payments", js: [/razorpay/i] },
//   { name: "PayPal", category: "Payments", js: [/paypal/i] }
// ];

// // ---------------- MAIN ----------------
// (async () => {
//   try {
//     console.log(`[DEBUG] Fetching ${targetUrl}`);

//     const res = await axios.get(targetUrl, {
//       httpsAgent,
//       timeout: 25000,
//       headers: {
//         "User-Agent":
//           "Mozilla/5.0 (Windows NT 10.0; Win64; x64) Chrome/120 Safari/537.36"
//       }
//     });

//     const html = res.data || "";
//     const headers = Object.fromEntries(
//       Object.entries(res.headers || {}).map(([k, v]) => [k.toLowerCase(), v])
//     );

//     const $ = cheerio.load(html);
//     const scripts = $("script").text().toLowerCase();

//     const found = [];

//     for (const rule of TECH_RULES) {
//       let detected = false;

//       if (rule.html) {
//         detected = rule.html.some(r => r.test(html));
//       }

//       if (!detected && rule.js) {
//         detected = rule.js.some(r => r.test(scripts));
//       }

//       if (!detected && rule.headers) {
//         detected = rule.headers.some(h => headers[h.toLowerCase()]);
//       }

//       if (detected) {
//         found.push({
//           name: rule.name,
//           category: rule.category,
//           confidence: 80,
//           version: null,
//           website: targetUrl
//         });
//       }
//     }

//     console.log(JSON.stringify({ technologies: found }, null, 2));

//   } catch (err) {
//     console.log(JSON.stringify({ error: err.message }));
//   }
// })();
/**
 * fallback_detect.js
 * JSON-driven technology detector (NO API)
 */

const axios = require("axios");
const https = require("https");
const cheerio = require("cheerio");
const fs = require("fs");
const path = require("path");

// ---- SSL FIX (Enterprise sites) ----
const httpsAgent = new https.Agent({
  rejectUnauthorized: false
});

// ---- INPUT ----
const targetUrl = process.argv[2];
if (!targetUrl) {
  console.log(JSON.stringify({ error: "URL missing" }));
  process.exit(0);
}

// ---- LOAD SIGNATURES ----
const signatures = JSON.parse(
  fs.readFileSync(path.join(__dirname, "tech_signatures.json"), "utf-8")
);

// ---- MAIN ----
(async () => {
  try {
    console.log(`[DEBUG] Fetching ${targetUrl}`);

    const res = await axios.get(targetUrl, {
      httpsAgent,
      timeout: 25000,
      headers: {
        "User-Agent":
          "Mozilla/5.0 (Windows NT 10.0; Win64; x64) Chrome/120 Safari/537.36"
      }
    });

    const html = res.data || "";
    const headers = Object.fromEntries(
      Object.entries(res.headers || {}).map(([k, v]) => [k.toLowerCase(), v])
    );

    const $ = cheerio.load(html);
    const scripts = $("script")
      .map((_, el) => $(el).attr("src") || "")
      .get()
      .join(" ")
      .toLowerCase();

    const meta = html.toLowerCase();
    const cookies = headers["set-cookie"]?.join(" ") || "";

    const results = [];

    for (const [tech, rules] of Object.entries(signatures)) {
      let detected = false;

      if (rules.scripts && rules.scripts.some(s => scripts.includes(s))) {
        detected = true;
      }

      if (!detected && rules.meta && rules.meta.some(m => meta.includes(m))) {
        detected = true;
      }

      if (!detected && rules.headers && rules.headers.some(h => headers[h])) {
        detected = true;
      }

      if (!detected && rules.cookies && rules.cookies.some(c => cookies.includes(c))) {
        detected = true;
      }

      if (detected) {
        results.push({
          name: tech,
          category: rules.category || "Technology",
          confidence: rules.confidence || 60,
          version: null,
          website: targetUrl
        });
      }
    }

    console.log(JSON.stringify({ technologies: results }, null, 2));

  } catch (err) {
    console.log(JSON.stringify({ error: err.message }));
  }
})();
