/** @type {import('tailwindcss').Config} */
import scrollbarHide from 'tailwind-scrollbar-hide'

export default {
  content: ['./index.html', './src/**/*.{vue,js,ts,}'],
  theme: {
    extend: {},
  },
  plugins: [scrollbarHide],
}
