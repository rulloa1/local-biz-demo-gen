#!/usr/bin/env python3
"""
Smoke Shop Demo Generator
Generates customized single-file HTML templates for smoke shop businesses.

Usage:
    python3 generate_demo.py --name "My Smoke Shop" --color "#16a34a" --theme light
    python3 generate_demo.py --name "Cloud Nine" --color "#7c3aed" --theme dark

Options:
    --name       Business name (required)
    --color      Primary color hex code (default: #16a34a)
    --theme      Theme: 'light' or 'dark' (default: light)
    --output     Output filename (default: {name}.html)
    --city       City name (default: Your City)
    --phone      Phone number (default: (555) 123-4567)
"""

import argparse
import html
import re
from pathlib import Path
from typing import Dict

# Template base for light theme (Verdant-style)
LIGHT_TEMPLATE = '''<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>{business_name} | Premium Smoke Shop</title>
  <script src="https://cdn.tailwindcss.com"></script>
  <script>
    tailwind.config = {{
      theme: {{
        extend: {{
          colors: {{
            sage: {{
              50: '#f8faf6',
              100: '#f0f4ed',
              200: '#dfe8d9',
              300: '#cdd8c5',
              400: '#a8bfa0',
              500: '#7fa67a',
              600: '#5d8d5e',
              700: '#4a7149',
              800: '#3a5839',
              900: '#2d452d',
            }}
          }}
        }}
      }}
    }}
  </script>
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Playfair+Display:wght@600;700;800&family=Inter:wght@400;500;600;700&display=swap" rel="stylesheet">
  <style>
    :root {{
      --primary-color: {color};
      --primary-hover: {color_hover};
      --primary-light: {color_light};
    }}

    * {{ box-sizing: border-box; }}
    html {{ scroll-behavior: smooth; }}
    body {{
      font-family: 'Inter', sans-serif;
      background-color: #f8faf6;
      color: #2d452d;
    }}
    h1, h2, h3, h4, h5, h6 {{ font-family: 'Playfair Display', serif; }}

    .btn-primary {{
      background-color: var(--primary-color) !important;
      color: #fff !important;
      transition: background-color 0.2s ease, transform 0.1s ease, box-shadow 0.2s ease;
    }}
    .btn-primary:hover {{
      background-color: var(--primary-hover) !important;
      transform: translateY(-1px);
      box-shadow: 0 8px 25px rgba(22, 163, 74, 0.25);
    }}

    .btn-outline {{
      border: 1.5px solid var(--primary-color) !important;
      color: var(--primary-color) !important;
      background: transparent !important;
      transition: background-color 0.2s ease, color 0.2s ease, transform 0.1s ease;
    }}
    .btn-outline:hover {{
      background-color: var(--primary-light) !important;
      transform: translateY(-1px);
    }}

    .text-primary {{ color: var(--primary-color) !important; }}
    .border-primary {{ border-color: var(--primary-color) !important; }}
    .bg-primary-light {{ background-color: var(--primary-light) !important; }}

    .backdrop-blur-header {{
      backdrop-filter: blur(14px);
      -webkit-backdrop-filter: blur(14px);
    }}

    .stars {{ color: #d97706; letter-spacing: 2px; }}

    .service-card {{
      transition: border-color 0.25s ease, transform 0.25s ease, box-shadow 0.25s ease;
    }}
    .service-card:hover {{
      border-color: var(--primary-color) !important;
      transform: translateY(-4px);
      box-shadow: 0 12px 40px rgba(22, 163, 74, 0.15);
    }}

    .review-card {{
      transition: border-color 0.25s ease, transform 0.25s ease;
    }}
    .review-card:hover {{
      border-color: var(--primary-color) !important;
      transform: translateY(-3px);
    }}

    .mobile-menu {{ display: none; }}
    .mobile-menu.open {{ display: flex; }}

    .leaf-pattern {{
      background-image: 
        radial-gradient(circle at 20% 50%, rgba(22, 163, 74, 0.03) 0%, transparent 50%),
        radial-gradient(circle at 80% 80%, rgba(22, 163, 74, 0.02) 0%, transparent 50%);
    }}
  </style>
</head>
<body class="bg-sage-50 text-sage-900 min-h-screen flex flex-col leaf-pattern">

  <header class="sticky top-0 z-50 w-full border-b border-sage-200 backdrop-blur-header" style="background-color: rgba(248, 250, 246, 0.85);">
    <div class="max-w-7xl mx-auto px-6 py-4 flex items-center justify-between">
      <a href="#" class="flex items-center gap-2 text-sage-900 font-bold text-xl tracking-tight">
        <svg width="28" height="28" viewBox="0 0 24 24" fill="none" xmlns="http://www.w3.org/2000/svg" style="color: var(--primary-color);">
          <path d="M12 22c0-6-4-10-9-10 0 5 4 9 9 10z" fill="currentColor" opacity="0.3"/>
          <path d="M12 22c0-6 4-10 9-10-1 5-4 9-9 10z" stroke="currentColor" stroke-width="1.5" fill="none"/>
          <path d="M12 22V10M12 16c-2-1-4-3-4-5" stroke="currentColor" stroke-width="1.5" stroke-linecap="round"/>
          <path d="M3 12c0-5 4-9 9-10" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" fill="none"/>
        </svg>
        {business_name}
      </a>
      <nav class="hidden md:flex items-center gap-8 text-sm font-medium text-sage-700">
        <a href="#services" class="hover:text-sage-900 transition-colors">Products</a>
        <a href="#about" class="hover:text-sage-900 transition-colors">About</a>
        <a href="#contact" class="hover:text-sage-900 transition-colors">Contact</a>
      </nav>
      <div class="hidden md:flex items-center gap-3">
        <a href="tel:{phone_link}" class="btn-primary px-5 py-2 rounded-full text-sm font-semibold">📞 Call Us</a>
      </div>
      <button
        id="mobile-menu-btn"
        class="md:hidden p-2 rounded-lg text-sage-700 hover:text-sage-900 hover:bg-sage-200 transition-colors"
        onclick="document.getElementById('mobile-nav').classList.toggle('open')"
      >
        <svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round">
          <line x1="3" y1="6" x2="21" y2="6"/>
          <line x1="3" y1="12" x2="21" y2="12"/>
          <line x1="3" y1="18" x2="21" y2="18"/>
        </svg>
      </button>
    </div>
    <div id="mobile-nav" class="mobile-menu md:hidden flex-col gap-1 px-6 pb-4 border-t border-sage-200 bg-sage-50 text-sage-700 text-sm font-medium">
      <a href="#services" class="block py-2 hover:text-sage-900" onclick="this.closest('#mobile-nav').classList.remove('open')">Products</a>
      <a href="#about" class="block py-2 hover:text-sage-900" onclick="this.closest('#mobile-nav').classList.remove('open')">About</a>
      <a href="#contact" class="block py-2 hover:text-sage-900" onclick="this.closest('#mobile-nav').classList.remove('open')">Contact</a>
      <a href="tel:{phone_link}" class="block mt-2 btn-primary text-center px-5 py-2 rounded-full font-semibold">📞 Call Us</a>
    </div>
  </header>

  <main class="flex-1 w-full">
    <section class="relative overflow-hidden w-full bg-sage-50 py-32 sm:py-44">
      <div class="absolute inset-0 pointer-events-none" style="background: radial-gradient(ellipse 80% 60% at 20% 20%, rgba(22, 163, 74, 0.08) 0%, #f8faf6 70%);"></div>
      <div class="relative z-10 max-w-5xl mx-auto px-6 text-center">
        <div class="inline-flex items-center gap-2 px-4 py-1.5 rounded-full border border-sage-300 bg-sage-100/60 text-sage-700 text-xs font-semibold uppercase tracking-widest mb-8">
          <svg width="12" height="12" viewBox="0 0 24 24" fill="currentColor" style="color: var(--primary-color);"><path d="M12 2C8.13 2 5 5.13 5 9c0 5.25 7 13 7 13s7-7.75 7-13c0-3.87-3.13-7-7-7zm0 9.5c-1.38 0-2.5-1.12-2.5-2.5s1.12-2.5 2.5-2.5 2.5 1.12 2.5 2.5-1.12 2.5-2.5 2.5z"/></svg>
          {city}
        </div>
        <h1 class="text-5xl sm:text-6xl md:text-7xl font-extrabold tracking-tight text-sage-900 leading-[1.08] mb-6">
          Premium Smoke
          <span class="block mt-1" style="color: var(--primary-color);">Products</span>
        </h1>
        <p class="text-lg sm:text-xl text-sage-700 max-w-2xl mx-auto mb-10 leading-relaxed">
          Quality products, knowledgeable staff, and fair prices. Your go-to destination for all your smoking needs.
        </p>
        <div class="flex flex-col sm:flex-row gap-4 justify-center">
          <a href="#contact" class="btn-primary px-8 py-4 rounded-full text-base font-semibold inline-flex items-center justify-center gap-2">
            <svg width="18" height="18" viewBox="0 0 24 24" fill="currentColor"><path d="M12 2C8.13 2 5 5.13 5 9c0 5.25 7 13 7 13s7-7.75 7-13c0-3.87-3.13-7-7-7zm0 9.5c-1.38 0-2.5-1.12-2.5-2.5s1.12-2.5 2.5-2.5 2.5 1.12 2.5 2.5-1.12 2.5-2.5 2.5z"/></svg>
            Visit Us
          </a>
          <a href="#services" class="btn-outline px-8 py-4 rounded-full text-base font-semibold inline-flex items-center justify-center gap-2">
            Explore <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"><path d="M5 12h14M12 5l7 7-7 7"/></svg>
          </a>
        </div>
      </div>
    </section>

    <section id="services" class="py-24 w-full bg-white border-t border-sage-200">
      <div class="max-w-7xl mx-auto px-6">
        <div class="text-center mb-14">
          <p class="text-xs font-bold uppercase tracking-widest mb-3" style="color: var(--primary-color);">Our Selection</p>
          <h2 class="text-3xl sm:text-4xl font-bold text-sage-900">Premium Products</h2>
        </div>
        <div class="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-6">
          <div class="service-card rounded-2xl border border-sage-200 bg-sage-50 p-6 flex flex-col gap-4">
            <div class="w-12 h-12 rounded-xl flex items-center justify-center bg-primary-light flex-shrink-0">
              <svg width="26" height="26" viewBox="0 0 24 24" fill="none" xmlns="http://www.w3.org/2000/svg" style="color: var(--primary-color);"><circle cx="12" cy="12" r="9" stroke="currentColor" stroke-width="1.8"/><circle cx="9" cy="9" r="2" fill="currentColor" opacity="0.4"/><circle cx="14" cy="14" r="3" stroke="currentColor" stroke-width="1.5" fill="none"/></svg>
            </div>
            <div><h3 class="text-sage-900 font-bold text-lg mb-2">Glass</h3><p class="text-sage-600 text-sm">Premium hand-blown glass pieces.</p></div>
          </div>
          <div class="service-card rounded-2xl border border-sage-200 bg-sage-50 p-6 flex flex-col gap-4">
            <div class="w-12 h-12 rounded-xl flex items-center justify-center bg-primary-light flex-shrink-0">
              <svg width="26" height="26" viewBox="0 0 24 24" fill="none" xmlns="http://www.w3.org/2000/svg" style="color: var(--primary-color);"><rect x="9" y="3" width="6" height="13" rx="3" stroke="currentColor" stroke-width="1.8"/><path d="M12 16v5M9 20h6" stroke="currentColor" stroke-width="1.8" stroke-linecap="round"/></svg>
            </div>
            <div><h3 class="text-sage-900 font-bold text-lg mb-2">Vaporizers</h3><p class="text-sage-600 text-sm">Latest vaporizer technology.</p></div>
          </div>
          <div class="service-card rounded-2xl border border-sage-200 bg-sage-50 p-6 flex flex-col gap-4">
            <div class="w-12 h-12 rounded-xl flex items-center justify-center bg-primary-light flex-shrink-0">
              <svg width="26" height="26" viewBox="0 0 24 24" fill="none" xmlns="http://www.w3.org/2000/svg" style="color: var(--primary-color);"><path d="M12 22c0-6-4-10-9-10 0 5 4 9 9 10z" fill="currentColor" opacity="0.3"/><path d="M12 22c0-6 4-10 9-10-1 5-4 9-9 10z" stroke="currentColor" stroke-width="1.5" fill="none"/></svg>
            </div>
            <div><h3 class="text-sage-900 font-bold text-lg mb-2">Hemp</h3><p class="text-sage-600 text-sm">Quality hemp and CBD products.</p></div>
          </div>
          <div class="service-card rounded-2xl border border-sage-200 bg-sage-50 p-6 flex flex-col gap-4">
            <div class="w-12 h-12 rounded-xl flex items-center justify-center bg-primary-light flex-shrink-0">
              <svg width="26" height="26" viewBox="0 0 24 24" fill="none" xmlns="http://www.w3.org/2000/svg" style="color: var(--primary-color);"><circle cx="12" cy="12" r="3" fill="currentColor" opacity="0.4"/><path d="M12 2v3M12 19v3M2 12h3M19 12h3" stroke="currentColor" stroke-width="2" stroke-linecap="round"/></svg>
            </div>
            <div><h3 class="text-sage-900 font-bold text-lg mb-2">Accessories</h3><p class="text-sage-600 text-sm">Everything you need.</p></div>
          </div>
        </div>
      </div>
    </section>

    <section id="contact" class="py-24 w-full bg-sage-50 relative overflow-hidden">
      <div class="relative z-10 max-w-4xl mx-auto px-6">
        <div class="rounded-3xl border border-sage-200 bg-white p-10 sm:p-14 text-center">
          <p class="text-xs font-bold uppercase tracking-widest mb-3" style="color: var(--primary-color);">Get In Touch</p>
          <h2 class="text-3xl sm:text-4xl font-bold text-sage-900 mb-4">Visit {business_name}</h2>
          <div class="grid grid-cols-1 sm:grid-cols-2 gap-6 mb-10">
            <div class="flex flex-col items-center gap-2 p-5 rounded-xl bg-sage-50 border border-sage-200">
              <svg width="22" height="22" viewBox="0 0 24 24" fill="currentColor" style="color: var(--primary-color);"><path d="M6.62 10.79c1.44 2.83 3.76 5.14 6.59 6.59l2.2-2.2c.27-.27.67-.36 1.02-.24 1.12.37 2.33.57 3.57.57.55 0 1 .45 1 1V20c0 .55-.45 1-1 1-9.39 0-17-7.61-17-17 0-.55.45-1 1-1h3.5c.55 0 1 .45 1 1 0 1.25.2 2.45.57 3.57.11.35.03.74-.25 1.02l-2.2 2.2z"/></svg>
              <p class="text-sage-600 text-xs uppercase tracking-widest font-semibold">Phone</p>
              <a href="tel:{phone_link}" class="text-sage-900 text-sm font-medium hover:text-primary transition-colors">{phone}</a>
            </div>
            <div class="flex flex-col items-center gap-2 p-5 rounded-xl bg-sage-50 border border-sage-200">
              <svg width="22" height="22" viewBox="0 0 24 24" fill="none" style="color: var(--primary-color);"><circle cx="12" cy="12" r="9" stroke="currentColor" stroke-width="2"/><path d="M12 7v5l3 3" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/></svg>
              <p class="text-sage-600 text-xs uppercase tracking-widest font-semibold">Hours</p>
              <p class="text-sage-900 text-sm font-medium text-center">Mon–Sat: 10am–9pm<br>Sun: 12pm–6pm</p>
            </div>
          </div>
          <a href="tel:{phone_link}" class="btn-primary px-8 py-4 rounded-full text-base font-semibold inline-flex items-center justify-center gap-2">
            <svg width="16" height="16" viewBox="0 0 24 24" fill="currentColor"><path d="M6.62 10.79c1.44 2.83 3.76 5.14 6.59 6.59l2.2-2.2c.27-.27.67-.36 1.02-.24 1.12.37 2.33.57 3.57.57.55 0 1 .45 1 1V20c0 .55-.45 1-1 1-9.39 0-17-7.61-17-17 0-.55.45-1 1-1h3.5c.55 0 1 .45 1 1 0 1.25.2 2.45.57 3.57.11.35.03.74-.25 1.02l-2.2 2.2z"/></svg>
            Call Now
          </a>
        </div>
      </div>
    </section>
  </main>

  <footer class="border-t border-sage-200 bg-sage-50 text-sage-600 py-8">
    <div class="max-w-7xl mx-auto px-6 text-center text-xs">
      <p>&copy; 2026 {business_name}. All rights reserved. | {city} · <a href="tel:{phone_link}" class="hover:text-sage-900">{phone}</a></p>
    </div>
  </footer>

</body>
</html>
'''

# Template base for dark theme (Cloud Nine-style)
DARK_TEMPLATE = '''<!DOCTYPE html>
<html lang="en" class="dark">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>{business_name} | Premium Smoke Shop</title>
  <script src="https://cdn.tailwindcss.com"></script>
  <script>
    tailwind.config = {{
      darkMode: 'class',
      theme: {{
        extend: {{
          colors: {{
            stone: {{
              950: '#0c0a09',
            }}
          }}
        }}
      }}
    }}
  </script>
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800;900&display=swap" rel="stylesheet">
  <style>
    :root {{
      --primary-color: {color};
      --primary-hover: {color_hover};
      --primary-light: {color_light};
    }}

    * {{ box-sizing: border-box; }}
    html {{ scroll-behavior: smooth; }}
    body {{
      font-family: 'Inter', sans-serif;
      background-color: #0c0a09;
      color: #fafaf9;
    }}

    .btn-primary {{
      background-color: var(--primary-color) !important;
      color: #fff !important;
      transition: background-color 0.2s ease, transform 0.1s ease, box-shadow 0.2s ease;
    }}
    .btn-primary:hover {{
      background-color: var(--primary-hover) !important;
      transform: translateY(-1px);
      box-shadow: 0 8px 25px rgba(124, 58, 237, 0.35);
    }}

    .btn-outline {{
      border: 1.5px solid var(--primary-color) !important;
      color: var(--primary-color) !important;
      background: transparent !important;
      transition: background-color 0.2s ease, color 0.2s ease, transform 0.1s ease;
    }}
    .btn-outline:hover {{
      background-color: var(--primary-light) !important;
      transform: translateY(-1px);
    }}

    .text-primary {{ color: var(--primary-color) !important; }}
    .border-primary {{ border-color: var(--primary-color) !important; }}
    .bg-primary-light {{ background-color: var(--primary-light) !important; }}

    .backdrop-blur-header {{
      backdrop-filter: blur(14px);
      -webkit-backdrop-filter: blur(14px);
    }}

    .stars {{ color: #f59e0b; letter-spacing: 2px; }}

    .service-card {{
      transition: border-color 0.25s ease, transform 0.25s ease, box-shadow 0.25s ease;
    }}
    .service-card:hover {{
      border-color: var(--primary-color) !important;
      transform: translateY(-4px);
      box-shadow: 0 12px 40px rgba(124, 58, 237, 0.2);
    }}

    .review-card {{
      transition: border-color 0.25s ease, transform 0.25s ease;
    }}
    .review-card:hover {{
      border-color: var(--primary-color) !important;
      transform: translateY(-3px);
    }}

    .mobile-menu {{ display: none; }}
    .mobile-menu.open {{ display: flex; }}
  </style>
</head>
<body class="bg-stone-950 text-stone-50 min-h-screen flex flex-col">

  <header class="sticky top-0 z-50 w-full border-b border-stone-800 backdrop-blur-header" style="background-color: rgba(12,10,9,0.85);">
    <div class="max-w-7xl mx-auto px-6 py-4 flex items-center justify-between">
      <a href="#" class="flex items-center gap-2 text-white font-bold text-xl tracking-tight">
        <svg width="28" height="28" viewBox="0 0 24 24" fill="none" xmlns="http://www.w3.org/2000/svg" style="color: var(--primary-color);"><path d="M18 10h-1.26A8 8 0 1 0 9 20h9a5 5 0 0 0 0-10z" fill="currentColor" opacity="0.9"/></svg>
        {business_name}
      </a>
      <nav class="hidden md:flex items-center gap-8 text-sm font-medium text-stone-300">
        <a href="#services" class="hover:text-white transition-colors">Products</a>
        <a href="#about" class="hover:text-white transition-colors">About</a>
        <a href="#contact" class="hover:text-white transition-colors">Contact</a>
      </nav>
      <div class="hidden md:flex items-center gap-3">
        <a href="tel:{phone_link}" class="btn-primary px-5 py-2 rounded-full text-sm font-semibold">📞 Call Us</a>
      </div>
      <button
        id="mobile-menu-btn"
        class="md:hidden p-2 rounded-lg text-stone-300 hover:text-white hover:bg-stone-800 transition-colors"
        onclick="document.getElementById('mobile-nav').classList.toggle('open')"
      >
        <svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round">
          <line x1="3" y1="6" x2="21" y2="6"/>
          <line x1="3" y1="12" x2="21" y2="12"/>
          <line x1="3" y1="18" x2="21" y2="18"/>
        </svg>
      </button>
    </div>
    <div id="mobile-nav" class="mobile-menu md:hidden flex-col gap-1 px-6 pb-4 border-t border-stone-800 bg-stone-950 text-stone-300 text-sm font-medium">
      <a href="#services" class="block py-2 hover:text-white" onclick="this.closest('#mobile-nav').classList.remove('open')">Products</a>
      <a href="#about" class="block py-2 hover:text-white" onclick="this.closest('#mobile-nav').classList.remove('open')">About</a>
      <a href="#contact" class="block py-2 hover:text-white" onclick="this.closest('#mobile-nav').classList.remove('open')">Contact</a>
      <a href="tel:{phone_link}" class="block mt-2 btn-primary text-center px-5 py-2 rounded-full font-semibold">📞 Call Us</a>
    </div>
  </header>

  <main class="flex-1 w-full">
    <section class="relative overflow-hidden w-full bg-stone-950 py-32 sm:py-44">
      <div class="absolute inset-0 pointer-events-none" style="background: radial-gradient(ellipse 80% 60% at 80% 10%, rgba(124,58,237,0.18) 0%, rgba(28,25,23,0.5) 50%, #0c0a09 80%);"></div>
      <div class="relative z-10 max-w-5xl mx-auto px-6 text-center">
        <div class="inline-flex items-center gap-2 px-4 py-1.5 rounded-full border border-stone-700 bg-stone-900/60 text-stone-400 text-xs font-semibold uppercase tracking-widest mb-8">
          <svg width="12" height="12" viewBox="0 0 24 24" fill="currentColor" style="color: var(--primary-color);"><path d="M12 2C8.13 2 5 5.13 5 9c0 5.25 7 13 7 13s7-7.75 7-13c0-3.87-3.13-7-7-7zm0 9.5c-1.38 0-2.5-1.12-2.5-2.5s1.12-2.5 2.5-2.5 2.5 1.12 2.5 2.5-1.12 2.5-2.5 2.5z"/></svg>
          {city}
        </div>
        <h1 class="text-5xl sm:text-6xl md:text-7xl font-extrabold tracking-tight text-white leading-[1.08] mb-6">
          Premium Smoke
          <span class="block mt-1" style="color: var(--primary-color);">Shop</span>
        </h1>
        <p class="text-lg sm:text-xl text-stone-400 max-w-2xl mx-auto mb-10 leading-relaxed">
          Quality products, knowledgeable staff, and fair prices. Your go-to destination for all your smoking needs.
        </p>
        <div class="flex flex-col sm:flex-row gap-4 justify-center">
          <a href="#contact" class="btn-primary px-8 py-4 rounded-full text-base font-semibold inline-flex items-center justify-center gap-2">
            <svg width="18" height="18" viewBox="0 0 24 24" fill="currentColor"><path d="M12 2C8.13 2 5 5.13 5 9c0 5.25 7 13 7 13s7-7.75 7-13c0-3.87-3.13-7-7-7zm0 9.5c-1.38 0-2.5-1.12-2.5-2.5s1.12-2.5 2.5-2.5 2.5 1.12 2.5 2.5-1.12 2.5-2.5 2.5z"/></svg>
            Visit Us
          </a>
          <a href="#services" class="btn-outline px-8 py-4 rounded-full text-base font-semibold inline-flex items-center justify-center gap-2">
            Explore <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"><path d="M5 12h14M12 5l7 7-7 7"/></svg>
          </a>
        </div>
      </div>
    </section>

    <section id="services" class="py-24 w-full bg-stone-900 border-t border-stone-800">
      <div class="max-w-7xl mx-auto px-6">
        <div class="text-center mb-14">
          <p class="text-xs font-bold uppercase tracking-widest mb-3" style="color: var(--primary-color);">Our Selection</p>
          <h2 class="text-3xl sm:text-4xl font-bold text-white">Premium Products</h2>
        </div>
        <div class="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-6">
          <div class="service-card rounded-2xl border border-stone-800 bg-stone-950/50 p-6 flex flex-col gap-4">
            <div class="w-12 h-12 rounded-xl flex items-center justify-center bg-primary-light flex-shrink-0">
              <svg width="26" height="26" viewBox="0 0 24 24" fill="none" xmlns="http://www.w3.org/2000/svg" style="color: var(--primary-color);"><circle cx="12" cy="12" r="9" stroke="currentColor" stroke-width="1.8"/><circle cx="9" cy="9" r="2" fill="currentColor" opacity="0.4"/><circle cx="14" cy="14" r="3" stroke="currentColor" stroke-width="1.5" fill="none"/></svg>
            </div>
            <div><h3 class="text-white font-bold text-lg mb-2">Glass</h3><p class="text-stone-400 text-sm">Premium hand-blown glass pieces.</p></div>
          </div>
          <div class="service-card rounded-2xl border border-stone-800 bg-stone-950/50 p-6 flex flex-col gap-4">
            <div class="w-12 h-12 rounded-xl flex items-center justify-center bg-primary-light flex-shrink-0">
              <svg width="26" height="26" viewBox="0 0 24 24" fill="none" xmlns="http://www.w3.org/2000/svg" style="color: var(--primary-color);"><rect x="9" y="3" width="6" height="13" rx="3" stroke="currentColor" stroke-width="1.8"/><path d="M12 16v5M9 20h6" stroke="currentColor" stroke-width="1.8" stroke-linecap="round"/></svg>
            </div>
            <div><h3 class="text-white font-bold text-lg mb-2">Vaporizers</h3><p class="text-stone-400 text-sm">Latest vaporizer technology.</p></div>
          </div>
          <div class="service-card rounded-2xl border border-stone-800 bg-stone-950/50 p-6 flex flex-col gap-4">
            <div class="w-12 h-12 rounded-xl flex items-center justify-center bg-primary-light flex-shrink-0">
              <svg width="26" height="26" viewBox="0 0 24 24" fill="none" xmlns="http://www.w3.org/2000/svg" style="color: var(--primary-color);"><path d="M12 22c0-6-4-10-9-10 0 5 4 9 9 10z" fill="currentColor" opacity="0.3"/><path d="M12 22c0-6 4-10 9-10-1 5-4 9-9 10z" stroke="currentColor" stroke-width="1.5" fill="none"/></svg>
            </div>
            <div><h3 class="text-white font-bold text-lg mb-2">Hemp</h3><p class="text-stone-400 text-sm">Quality hemp and CBD products.</p></div>
          </div>
          <div class="service-card rounded-2xl border border-stone-800 bg-stone-950/50 p-6 flex flex-col gap-4">
            <div class="w-12 h-12 rounded-xl flex items-center justify-center bg-primary-light flex-shrink-0">
              <svg width="26" height="26" viewBox="0 0 24 24" fill="none" xmlns="http://www.w3.org/2000/svg" style="color: var(--primary-color);"><circle cx="12" cy="12" r="3" fill="currentColor" opacity="0.4"/><path d="M12 2v3M12 19v3M2 12h3M19 12h3" stroke="currentColor" stroke-width="2" stroke-linecap="round"/></svg>
            </div>
            <div><h3 class="text-white font-bold text-lg mb-2">Accessories</h3><p class="text-stone-400 text-sm">Everything you need.</p></div>
          </div>
        </div>
      </div>
    </section>

    <section id="contact" class="py-24 w-full bg-stone-950 relative overflow-hidden">
      <div class="relative z-10 max-w-4xl mx-auto px-6">
        <div class="rounded-3xl border border-stone-800 bg-stone-900/50 p-10 sm:p-14 text-center">
          <p class="text-xs font-bold uppercase tracking-widest mb-3" style="color: var(--primary-color);">Get In Touch</p>
          <h2 class="text-3xl sm:text-4xl font-bold text-white mb-4">Visit {business_name}</h2>
          <div class="grid grid-cols-1 sm:grid-cols-2 gap-6 mb-10">
            <div class="flex flex-col items-center gap-2 p-5 rounded-xl bg-stone-950/60 border border-stone-800">
              <svg width="22" height="22" viewBox="0 0 24 24" fill="currentColor" style="color: var(--primary-color);"><path d="M6.62 10.79c1.44 2.83 3.76 5.14 6.59 6.59l2.2-2.2c.27-.27.67-.36 1.02-.24 1.12.37 2.33.57 3.57.57.55 0 1 .45 1 1V20c0 .55-.45 1-1 1-9.39 0-17-7.61-17-17 0-.55.45-1 1-1h3.5c.55 0 1 .45 1 1 0 1.25.2 2.45.57 3.57.11.35.03.74-.25 1.02l-2.2 2.2z"/></svg>
              <p class="text-stone-400 text-xs uppercase tracking-widest font-semibold">Phone</p>
              <a href="tel:{phone_link}" class="text-white text-sm font-medium hover:text-primary transition-colors">{phone}</a>
            </div>
            <div class="flex flex-col items-center gap-2 p-5 rounded-xl bg-stone-950/60 border border-stone-800">
              <svg width="22" height="22" viewBox="0 0 24 24" fill="none" style="color: var(--primary-color);"><circle cx="12" cy="12" r="9" stroke="currentColor" stroke-width="2"/><path d="M12 7v5l3 3" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/></svg>
              <p class="text-stone-400 text-xs uppercase tracking-widest font-semibold">Hours</p>
              <p class="text-white text-sm font-medium text-center">Mon–Sat: 10am–9pm<br>Sun: 12pm–6pm</p>
            </div>
          </div>
          <a href="tel:{phone_link}" class="btn-primary px-8 py-4 rounded-full text-base font-semibold inline-flex items-center justify-center gap-2">
            <svg width="16" height="16" viewBox="0 0 24 24" fill="currentColor"><path d="M6.62 10.79c1.44 2.83 3.76 5.14 6.59 6.59l2.2-2.2c.27-.27.67-.36 1.02-.24 1.12.37 2.33.57 3.57.57.55 0 1 .45 1 1V20c0 .55-.45 1-1 1-9.39 0-17-7.61-17-17 0-.55.45-1 1-1h3.5c.55 0 1 .45 1 1 0 1.25.2 2.45.57 3.57.11.35.03.74-.25 1.02l-2.2 2.2z"/></svg>
            Call Now
          </a>
        </div>
      </div>
    </section>
  </main>

  <footer class="border-t border-stone-800 bg-stone-950 text-stone-400 py-8">
    <div class="max-w-7xl mx-auto px-6 text-center text-xs">
      <p>&copy; 2026 {business_name}. All rights reserved. | {city} · <a href="tel:{phone_link}" class="hover:text-stone-300">{phone}</a></p>
    </div>
  </footer>

</body>
</html>
'''


def hex_to_rgb(hex_color: str) -> tuple[int, int, int]:
    """Convert a validated hexadecimal color to an RGB tuple."""
    return tuple(int(hex_color[i:i + 2], 16) for i in (1, 3, 5))


def darken_color(hex_color: str, factor: float = 0.8) -> str:
    """Darken a hex color by multiplying RGB values."""
    r, g, b = hex_to_rgb(hex_color)
    r = max(0, int(r * factor))
    g = max(0, int(g * factor))
    b = max(0, int(b * factor))
    return f"#{r:02x}{g:02x}{b:02x}"


def color_to_rgba(hex_color: str, alpha: float = 0.12) -> str:
    """Convert hex color to RGBA string."""
    r, g, b = hex_to_rgb(hex_color)
    return f"rgba({r}, {g}, {b}, {alpha})"


def sanitize_filename(name: str) -> str:
    """Convert business name to valid filename."""
    name = name.lower().strip()
    name = re.sub(r'[^a-z0-9]+', '-', name)
    name = name.strip('-')
    return f"{name}.html"


def format_phone(phone: str) -> str:
    """Format phone number for tel: links."""
    digits = re.sub(r'\D', '', phone)
    return digits


def generate_demo(
    business_name: str,
    color: str = "#16a34a",
    theme: str = "light",
    output: str = None,
    city: str = "Your City",
    phone: str = "(555) 123-4567"
) -> str:
    """Generate a customized smoke shop template."""
    
    # Validate inputs
    if not business_name:
        raise ValueError("Business name is required")
    
    if not re.fullmatch(r"#[0-9a-fA-F]{6}", color):
        raise ValueError("Color must be a valid hex code (e.g., #16a34a)")
    
    if theme not in ['light', 'dark']:
        raise ValueError("Theme must be 'light' or 'dark'")
    
    # Calculate derived colors
    color_hover = darken_color(color)
    color_light = color_to_rgba(color)
    phone_link = format_phone(phone)
    
    # Select template
    template = LIGHT_TEMPLATE if theme == 'light' else DARK_TEMPLATE
    
    # Format template
    rendered_html = template.format(
        business_name=html.escape(business_name, quote=True),
        color=color,
        color_hover=color_hover,
        color_light=color_light,
        city=html.escape(city, quote=True),
        phone=html.escape(phone, quote=True),
        phone_link=phone_link
    )
    
    # Determine output filename
    if not output:
        output = sanitize_filename(business_name)
    
    return rendered_html, output


def main():
    parser = argparse.ArgumentParser(
        description="Generate customized smoke shop demo sites",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  python3 generate_demo.py --name "My Smoke Shop" --color "#16a34a" --theme light
  python3 generate_demo.py --name "Cloud Nine" --color "#7c3aed" --theme dark --city Denver
        """
    )
    
    parser.add_argument('--name', required=True, help='Business name')
    parser.add_argument('--color', default='#16a34a', help='Primary color hex code')
    parser.add_argument('--theme', choices=['light', 'dark'], default='light', help='Theme style')
    parser.add_argument('--output', help='Output filename')
    parser.add_argument('--city', default='Your City', help='City name')
    parser.add_argument('--phone', default='(555) 123-4567', help='Phone number')
    
    args = parser.parse_args()
    
    try:
        html, filename = generate_demo(
            business_name=args.name,
            color=args.color,
            theme=args.theme,
            output=args.output,
            city=args.city,
            phone=args.phone
        )
        
        # Write to file
        output_path = Path(filename)
        output_path.write_text(html)
        
        print(f"✓ Generated: {filename}")
        print(f"  Business: {args.name}")
        print(f"  Theme: {args.theme.capitalize()}")
        print(f"  Color: {args.color}")
        print(f"  City: {args.city}")
        print(f"  Phone: {args.phone}")
        
    except ValueError as e:
        print(f"✗ Error: {e}")
        exit(1)


if __name__ == '__main__':
    main()
