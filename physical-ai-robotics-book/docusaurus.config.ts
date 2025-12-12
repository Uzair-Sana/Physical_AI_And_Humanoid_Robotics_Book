import {themes as prismThemes} from 'prism-react-renderer';
import type {Config} from '@docusaurus/types';
import type * as Preset from '@docusaurus/preset-classic';

// This runs in Node.js - Don't use client-side code here (browser APIs, JSX...)

const config: Config = {
  title: 'Physical AI & Humanoid Robotics',
  tagline: 'A Spec-Driven Textbook for Embodied Intelligence, Humanoid Robots, and AI-Powered Robotics',
  favicon: 'img/favicon.ico',

  // Future flags, see https://docusaurus.io/docs/api/docusaurus-config#future
  future: {
    v4: true, // Improve compatibility with the upcoming Docusaurus v4
  },

  // Set the production url of your site here
  url: 'https://Uzair-Sana.github.io',
  // Set the /<baseUrl>/ pathname under which your site is served
  // For GitHub pages deployment, it is often '/<projectName>/'
  baseUrl: '/Physical_AI_And_Humanoid_Robotics_Book/',

  // GitHub pages deployment config.
  // If you aren't using GitHub pages, you don't need these.
  organizationName: 'Uzair-Sana', // Usually your GitHub org/user name.
  projectName: 'Physical_AI_And_Humanoid_Robotics_Book', // Usually your repo name.
  deploymentBranch: 'gh-pages',
  trailingSlash: false,
  presets: [
    [
      'classic',
      {
        docs: {
          path: 'docs',          // <--- use the docs inside physical-ai-robotics-book
          routeBasePath: '/',    // <--- this makes your book the HOME PAGE
          sidebarPath: require.resolve('./sidebars.js'),
        },
        theme: {
          customCss: require.resolve('./src/css/custom.css'),
        },
      },
    ],
  ],

  onBrokenLinks: 'throw',

  // Even if you don't use internationalization, you can use this field to set
  // useful metadata like html lang. For example, if your site is Chinese, you
  // may want to replace "en" with "zh-Hans".
  i18n: {
    defaultLocale: 'en',
    locales: ['en'],
  },

  presets: [
    [
      'classic',
      {
        docs: {
          sidebarPath: './sidebars.ts',
          routeBasePath: '/docs',
          // Please change this to your repo.
          // Remove this to remove the "edit this page" links.
          editUrl:
            'https://github.com/facebook/docusaurus/tree/main/packages/create-docusaurus/templates/shared/',
        },
        blog: {
          showReadingTime: true,
          feedOptions: {
            type: ['rss', 'atom'],
            xslt: true,
          },
          // Please change this to your repo.
          // Remove this to remove the "edit this page" links.
          editUrl:
            'https://github.com/facebook/docusaurus/tree/main/packages/create-docusaurus/templates/shared/',
          // Useful options to enforce blogging best practices
          onInlineTags: 'warn',
          onInlineAuthors: 'warn',
          onUntruncatedBlogPosts: 'warn',
        },
        theme: {
          customCss: './src/css/custom.css',
        },
      } satisfies Preset.Options,
    ],
  ],

  themeConfig: {
    // Replace with your project's social card
    image: 'img/docusaurus-social-card.jpg',
    colorMode: {
      respectPrefersColorScheme: true,
    },
    navbar: {
      title: 'Physical AI & Humanoid Robotics',
      logo: {
        alt: 'My Site Logo',
        src: 'img/logo.svg',
      },
      items: [
        {
          type: 'doc',
          docId: 'introduction/introduction',
          position: 'left',
          label: 'Introduction',
        },
        {
          type: 'doc',
          docId: 'modules/ros2/ros2-fundamentals',
          position: 'left',
          label: 'ROS 2',
        },
        {
          type: 'doc',
          docId: 'modules/gazebo-unity/index',
          position: 'left',
          label: 'Gazebo & Unity',
        },
        {
          type: 'doc',
          docId: 'modules/nvidia-isaac/index',
          position: 'left',
          label: 'NVIDIA Isaac',
        },
        {
          type: 'doc',
          docId: 'modules/vla-capstone/index',
          position: 'left',
          label: 'VLA & Capstone',
        },
        {
          href: 'https://github.com/physical-ai-robotics/physical-ai-robotics-book',
          label: 'GitHub',
          position: 'right',
        },
      ],
    },
    footer: {
      style: 'dark',
      links: [
        {
          title: 'Docs',
          items: [
            {
              label: 'Introduction',
              to: '/physical-ai-robotics-book/docs/introduction',
            },
            {
              label: 'ROS 2',
              to: '/physical-ai-robotics-book/docs/modules/ros2',
            },
            {
              label: 'Gazebo & Unity',
              to: '/physical-ai-robotics-book/docs/modules/gazebo-unity',
            },
            {
              label: 'NVIDIA Isaac',
              to: '/physical-ai-robotics-book/docs/modules/nvidia-isaac',
            },
            {
              label: 'VLA & Capstone',
              to: '/physical-ai-robotics-book/docs/modules/vla-capstone',
            },
          ],
        },
        {
          title: 'Community',
          items: [
            {
              label: 'GitHub Discussions',
              href: '#',
            },
            {
              label: 'Discord',
              href: '#',
            },
          ],
        },
        {
          title: 'More',
          items: [
            {
              label: 'Blog',
              to: '/physical-ai-robotics-book/blog',
            },
            {
              label: 'GitHub',
              href: 'https://github.com/physical-ai-robotics/physical-ai-robotics-book',
            },
          ],
        },
      ],
      copyright: `Copyright © ${new Date().getFullYear()} Physical AI & Humanoid Robotics, Inc. Built with Docusaurus.`,
    },
    prism: {
      theme: prismThemes.github,
      darkTheme: prismThemes.dracula,
    },
  } satisfies Preset.ThemeConfig,
};

export default config;
