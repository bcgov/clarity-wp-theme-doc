import { defineConfig } from 'vitepress'

// Pages live at https://bcgov.github.io/clarity-wp-theme-doc/
export default defineConfig({
  lang: 'en-CA',
  title: 'Clarity pattern guide',
  description: 'For content editors using the Clarity: BC Public Service Web Theme',
  base: '/clarity-wp-theme-doc/',
  srcExclude: ['README.md'],
  appearance: false,
  cleanUrls: false,
  ignoreDeadLinks: true,
  themeConfig: {
    siteTitle: 'Clarity pattern guide',
    sidebar: [
      {
        "text": "Guide home",
        "link": "/"
      },
      {
        "text": "About Clarity and this guide",
        "link": "/about"
      },
      {
        "text": "Patterns",
        "items": [
          {
            "text": "Cards and panels",
            "link": "/cards-and-panels"
          },
          {
            "text": "Text and columns",
            "link": "/text-and-columns"
          },
          {
            "text": "Images and introductions",
            "link": "/images-and-introductions"
          },
          {
            "text": "Lists and checklists",
            "link": "/lists-and-checklists"
          },
          {
            "text": "Links",
            "link": "/links"
          },
          {
            "text": "Tabs and accordions",
            "link": "/tabs-and-accordions"
          },
          {
            "text": "Steps and processes",
            "link": "/steps-and-processes"
          },
          {
            "text": "Comparisons and tables",
            "link": "/comparisons-and-tables"
          },
          {
            "text": "Notices and callouts",
            "link": "/notices-and-callouts"
          },
          {
            "text": "News and events",
            "link": "/news-and-events"
          },
          {
            "text": "Contact and support",
            "link": "/contact-and-support"
          }
        ]
      },
      {
        "text": "Editing content",
        "items": [
          {
            "text": "Write and format text",
            "link": "/write-text"
          },
          {
            "text": "Select, move and copy",
            "link": "/select-move"
          },
          {
            "text": "Links and anchors",
            "link": "/links-anchors"
          },
          {
            "text": "Images, documents and video",
            "link": "/images-documents"
          },
          {
            "text": "Find, edit and manage pages",
            "link": "/find-pages"
          },
          {
            "text": "Save, preview and publish",
            "link": "/save-publish"
          }
        ]
      },
      {
        "text": "Reference",
        "items": [
          {
            "text": "Editor basics",
            "link": "/editor-basics"
          },
          {
            "text": "Page parts",
            "link": "/page-parts"
          },
          {
            "text": "Keep patterns working",
            "link": "/keep-patterns-working"
          },
          {
            "text": "Heading levels",
            "link": "/heading-levels"
          },
          {
            "text": "Icons",
            "link": "/icons"
          },
          {
            "text": "Sources",
            "link": "/sources"
          }
        ]
      },
      {
        "text": "Help",
        "items": [
          {
            "text": "Troubleshooting and help",
            "link": "/troubleshooting"
          }
        ]
      },
      {
        "text": "For developers",
        "items": [
          {
            "text": "Maintaining the theme",
            "link": "/developers"
          }
        ]
      }
    ],
    outline: { level: 2, label: 'On this page' },
    search: {
      provider: 'local',
      options: {
        translations: {
          button: { buttonText: 'Search the guide', buttonAriaLabel: 'Search the guide' }
        }
      }
    },
    docFooter: { prev: 'Previous', next: 'Next' },
    editLink: {
      pattern: 'https://github.com/bcgov/clarity-wp-theme-doc/edit/main/docs/:path',
      text: 'Edit this page on GitHub'
    },
    socialLinks: [{ icon: 'github', link: 'https://github.com/bcgov/clarity-wp-theme-doc' }],
    returnToTopLabel: 'Back to top',
    sidebarMenuLabel: 'Guide menu',
    darkModeSwitchLabel: 'Appearance'
  }
})
