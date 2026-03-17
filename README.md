# Local Business Demo Generator

A Python utility to generate customized, single-file HTML templates for smoke shop businesses. Perfect for quickly creating sales pitch demos to show potential clients.

## Features

- **Two Theme Options**: Light (organic/eco-conscious) or Dark (premium/luxury)
- **Customizable Colors**: Change the primary brand color with a single hex code
- **Business Details**: Automatically populate business name, city, and phone number
- **No Dependencies**: Pure Python, no external packages required
- **Production-Ready**: Generates fully responsive, mobile-friendly HTML files
- **Zero Build Step**: Output files work immediately in any browser

## Installation

Clone the repository and make the script executable:

```bash
git clone https://github.com/rulloa1/local-biz-demo-gen.git
cd local-biz-demo-gen
chmod +x generate_demo.py
```

## Usage

### Basic Usage

Generate a light-themed template for a business:

```bash
python3 generate_demo.py --name "My Smoke Shop" --color "#16a34a"
```

### Dark Theme

Create a dark/premium-style template:

```bash
python3 generate_demo.py --name "Cloud Nine" --color "#7c3aed" --theme dark
```

### With City and Phone

Include location and contact details:

```bash
python3 generate_demo.py \
  --name "Verdant Smoke Shop" \
  --color "#16a34a" \
  --city "Portland, OR" \
  --phone "(503) 555-0123"
```

### Custom Output Filename

Specify a custom output filename:

```bash
python3 generate_demo.py \
  --name "My Shop" \
  --output "my-custom-shop.html"
```

## Command-Line Options

| Option | Required | Default | Description |
|--------|----------|---------|-------------|
| `--name` | Yes | — | Business name |
| `--color` | No | `#16a34a` | Primary color (hex code) |
| `--theme` | No | `light` | Theme style: `light` or `dark` |
| `--city` | No | `Your City` | City name |
| `--phone` | No | `(555) 123-4567` | Phone number |
| `--output` | No | Auto-generated | Output HTML filename |

## Color Suggestions

**By Vibe:**
- `#16a34a` — Green (natural, organic, eco-friendly)
- `#7c3aed` — Purple (premium, luxurious, smoky)
- `#0ea5e9` — Sky Blue (clean, modern, fresh)
- `#dc2626` — Red (bold, energetic, attention-grabbing)
- `#d97706` — Amber (warm, welcoming, earthy)

## Theme Comparison

### Light Theme (Verdant)
- Clean, modern aesthetic
- Light background with green accents
- Perfect for eco-conscious, organic brands
- Playfair Display + Inter typography
- Botanical design elements

### Dark Theme (Cloud Nine)
- Premium, luxury feel
- Dark stone background with accent colors
- Perfect for high-end, premium brands
- Inter typography with bold headlines
- Minimalist, sophisticated design

## Generated Template Features

Every generated template includes:

- **Responsive Design** — Works perfectly on mobile, tablet, and desktop
- **Hero Section** — Eye-catching headline with CTAs
- **Services Grid** — 4-column product/service showcase
- **About Section** — Business story and key features
- **Contact Section** — Phone, hours, and location info
- **Mobile Navigation** — Hamburger menu for small screens
- **Smooth Animations** — Hover effects and transitions
- **Customizable Colors** — Single CSS variable for brand color
- **No Dependencies** — Pure HTML, CSS, and Tailwind CDN

## Customization After Generation

Once generated, you can easily customize the HTML file:

1. **Change Business Name**: Search for the business name and replace it
2. **Update Contact Info**: Modify phone number, address, and hours
3. **Edit Services**: Update the 4 service cards with your offerings
4. **Swap Colors**: Change the `--primary-color` CSS variable at the top
5. **Add Reviews**: Insert customer testimonials in the reviews section

## Deployment

### Netlify Drop (Recommended)

1. Generate your HTML file
2. Go to [app.netlify.com/drop](https://app.netlify.com/drop)
3. Drag and drop your HTML file
4. Get a shareable URL instantly

### GitHub Pages

1. Create a GitHub repository
2. Upload the HTML file
3. Enable GitHub Pages in repository settings
4. Share the generated URL

### Any Static Host

The generated file works on any static hosting service:
- Vercel
- AWS S3
- Firebase Hosting
- Any web server

## Examples

### Example 1: Eco-Conscious Shop

```bash
python3 generate_demo.py \
  --name "Verdant Collective" \
  --color "#16a34a" \
  --theme light \
  --city "Portland, OR" \
  --phone "(503) 555-0100"
```

Output: `verdant-collective.html`

### Example 2: Premium Luxury Shop

```bash
python3 generate_demo.py \
  --name "Cloud Nine Smoke House" \
  --color "#7c3aed" \
  --theme dark \
  --city "Denver, CO" \
  --phone "(303) 555-0199"
```

Output: `cloud-nine-smoke-house.html`

### Example 3: Modern Urban Shop

```bash
python3 generate_demo.py \
  --name "Urban Smoke" \
  --color "#0ea5e9" \
  --theme light \
  --city "Seattle, WA" \
  --phone "(206) 555-0150"
```

Output: `urban-smoke.html`

## Troubleshooting

### "Color must be a valid hex code"

Make sure your color is in the format `#RRGGBB`:
- ✓ Correct: `#16a34a`, `#7c3aed`, `#0ea5e9`
- ✗ Wrong: `16a34a`, `green`, `rgb(22, 163, 74)`

### "Theme must be 'light' or 'dark'"

Only two themes are supported:
```bash
python3 generate_demo.py --name "Shop" --theme light   # ✓
python3 generate_demo.py --name "Shop" --theme dark    # ✓
python3 generate_demo.py --name "Shop" --theme modern  # ✗
```

### File not generated

Check that you have write permissions in the current directory and that the business name is valid.

## Development

### Running Tests

```bash
python3 -m pytest test_generate_demo.py
```

### Contributing

Contributions are welcome! Please:

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Submit a pull request

## License

MIT License — feel free to use for personal and commercial projects.

## Support

For issues, questions, or feature requests, please open an issue on GitHub.

---

**Made with ❤️ for smoke shop owners and entrepreneurs**
