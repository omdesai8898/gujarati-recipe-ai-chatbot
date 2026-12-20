/** @type {import('tailwindcss').Config} */
export default {
  content: [
    "./index.html",
    "./src/**/*.{js,ts,jsx,tsx}",
  ],
  theme: {
    extend: {
      colors: {
        cream: {
          50: '#FCF9F4',
          100: '#FAF7F2',
          200: '#F5EFEB',
          300: '#EFE6DF',
        },
        saffron: {
          50: '#FFF7ED',
          100: '#FFEDD5',
          200: '#FED7AA',
          400: '#FB923C',
          500: '#F97316',
          600: '#EA580C', // Primary Kesar Saffron from Stitch
          700: '#C2410C',
          800: '#9A3412',
        },
        herb: {
          50: '#F0FDF4',
          100: '#DCFCE7',
          500: '#22C55E',
          600: '#16A34A',
          700: '#15803D', // Secondary Lili Kothmir from Stitch
          800: '#166534',
        },
        charcoal: {
          700: '#374151',
          800: '#1F2937',
          900: '#111827',
          950: '#1C1917',
        }
      },
      fontFamily: {
        serif: ['Newsreader', 'Georgia', 'serif'],
        sans: ['"Plus Jakarta Sans"', 'Inter', 'sans-serif'],
      },
      boxShadow: {
        'warm-sm': '0 2px 8px -1px rgba(78, 62, 53, 0.05), 0 1px 3px 0 rgba(78, 62, 53, 0.03)',
        'warm-md': '0 10px 25px -4px rgba(234, 88, 12, 0.08), 0 4px 10px -2px rgba(78, 62, 53, 0.04)',
        'warm-lg': '0 20px 35px -5px rgba(234, 88, 12, 0.12), 0 8px 16px -4px rgba(78, 62, 53, 0.06)',
      }
    },
  },
  plugins: [],
}
