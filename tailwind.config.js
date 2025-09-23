/** @type {import('tailwindcss').Config} */
module.exports = {
  content: [
    "./frontend/**/*.{vue,js,ts,jsx,tsx}",
    "./paginas/**/*.html",
  ],
  theme: {
    colors: {
      // Colores básicos (mantener algunos esenciales)
      transparent: 'transparent',
      current: 'currentColor',
      white: '#ffffff',
      black: '#000000',
      
      // Sobrescribir completamente con MAES3
      primary: {
        50: '#FFF8E1',
        100: '#FFECB3',
        200: '#FFE082',
        300: '#FFD54F',
        400: '#FFCA28',
        500: '#FFC61B', // MAES3 Yellow
        600: '#E6B218',
        700: '#CC9E15',
        800: '#B38A12',
        900: '#996F0D',
      },
      secondary: {
        50: '#F5F5F5',
        100: '#EEEEEE',
        200: '#E0E0E0',
        300: '#BDBDBD',
        400: '#757575',
        500: '#333333', // MAES3 Gray
        600: '#2B2B2B',
        700: '#232323',
        800: '#1B1B1B',
        900: '#000000', // MAES3 Black
      },
      // Reemplazar colores azules con MAES3
      blue: {
        50: '#FFF8E1',
        100: '#FFECB3',
        200: '#FFE082',
        300: '#FFD54F',
        400: '#FFCA28',
        500: '#FFC61B', // Azul ahora es amarillo MAES3
        600: '#E6B218',
        700: '#CC9E15',
        800: '#B38A12',
        900: '#996F0D',
      },
      indigo: {
        50: '#FFF8E1',
        100: '#FFECB3',
        200: '#FFE082',
        300: '#FFD54F',
        400: '#FFCA28',
        500: '#FFC61B', // Indigo ahora es amarillo MAES3
        600: '#E6B218',
        700: '#CC9E15',
        800: '#B38A12',
        900: '#996F0D',
      },
      yellow: {
        50: '#FFF8E1',
        100: '#FFECB3',
        200: '#FFE082',
        300: '#FFD54F',
        400: '#FFCA28',
        500: '#FFC61B', // MAES3 Yellow
        600: '#E6B218',
        700: '#CC9E15',
        800: '#B38A12',
        900: '#996F0D',
      },
      // Colores específicos de MAES3 (mantener compatibilidad)
      'yellow-primary': '#FFC61B',
      'yellow-hover': '#E6B218',
      'maes3-black': '#000000',
      'maes3-gray': '#333333',
      // Grises (necesarios para UI)
      gray: {
        50: '#F9FAFB',
        100: '#F3F4F6',
        200: '#E5E7EB',
        300: '#D1D5DB',
        400: '#9CA3AF',
        500: '#6B7280',
        600: '#4B5563',
        700: '#374151',
        800: '#1F2937',
        900: '#111827',
      },
      // Colores de estado (mantener funcionalidad)
      red: {
        50: '#FEF2F2',
        100: '#FEE2E2',
        400: '#F87171',
        500: '#EF4444',
        600: '#DC2626',
        700: '#B91C1C',
        800: '#991B1B',
        900: '#7F1D1D',
      },
      green: {
        50: '#F0FDF4',
        100: '#DCFCE7',
        200: '#BBF7D0',
        400: '#4ADE80',
        500: '#22C55E',
        600: '#16A34A',
        700: '#15803D',
        800: '#166534',
        900: '#14532D',
      },
    },
    extend: {
      fontFamily: {
        sans: ['Inter', 'system-ui', 'sans-serif'],
      },
      animation: {
        'float': 'float 6s ease-in-out infinite',
      },
      keyframes: {
        float: {
          '0%, 100%': { transform: 'translateY(0px)' },
          '50%': { transform: 'translateY(-20px)' },
        }
      }
    }
  },
  plugins: [],
}
