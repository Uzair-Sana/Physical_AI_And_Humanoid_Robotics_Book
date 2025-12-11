import React from 'react';
import Layout from '@theme/Layout';

function Home() {
  return (
    <Layout
      title={`Hello from Docusaurus`}
      description="Description will go into a meta tag in <head />">
      <header className="hero hero--primary hero--dark text--center">
        <div className="container">
          <h1 className="hero__title">Physical AI & Humanoid Robotics</h1>
          <p className="hero__subtitle">A Spec-Driven Textbook for Embodied Intelligence, Humanoid Robots, and AI-Powered Robotics</p>
          <div className="margin-top--md">
            <a className="button button--secondary button--lg" href="/physical-ai-robotics-book/docs/introduction">
              Start Reading
            </a>
          </div>
        </div>
      </header>
      <main>
        <section className="padding-vert--xl">
          <div className="container">
            <div className="row">
              <div className="col col--6">
                <h2>ROS 2: Robotic Operating System</h2>
                <p>Master the fundamentals of ROS 2 for building robust robotic applications. Learn about nodes, topics, services, and actions, and how to integrate Python for advanced control.</p>
              </div>
              <div className="col col--6">
                <h2>Gazebo & Unity: Humanoid Simulation</h2>
                <p>Create and visualize realistic humanoid robot simulations. Explore physics, sensor integration, and experiment with robot designs in virtual environments.</p>
              </div>
            </div>
            <div className="row margin-top--lg">
              <div className="col col--6">
                <h2>NVIDIA Isaac Sim: AI-Robot Brain</h2>
                <p>Develop AI-powered perception, navigation, and reinforcement learning pipelines using NVIDIA Isaac Sim and Isaac ROS. Transfer advanced autonomous behaviors to real hardware.</p>
              </div>
              <div className="col col--6">
                <h2>VLA Systems: Autonomous Humanoid Behavior</h2>
                <p>Integrate conversational AI, cognitive planning, and multi-modal interaction to create fully autonomous humanoid robots capable of complex tasks.</p>
              </div>
            </div>
          </div>
        </section>

        <section className="padding-vert--xl theme--dark">
          <div className="container">
            <div className="row">
              <div className="col col--12 text--center">
                <h2>Course Overview</h2>
                <p>
                  This textbook provides a comprehensive exploration of Physical AI and humanoid robotics,
                  structured into modules that cover foundational concepts, essential tools, and advanced applications.
                  Each module is designed to build practical skills through hands-on labs and real-world simulations.
                </p>
                <p>
                  Our curriculum spans from introductory principles to cutting-edge topics in visual language-action (VLA)
                  systems and capstone projects, preparing students for the future of AI-powered robotics.
                </p>
              </div>
            </div>
          </div>
        </section>

        <section className="padding-vert--xl">
          <div className="container">
            <div className="row">
              <div className="col col--12 text--center">
                <h2>Author & Project Information</h2>
                <p>
                  This textbook is a collaborative project dedicated to advancing education in Physical AI and humanoid robotics.
                  Developed using a spec-driven approach, it ensures comprehensive coverage and practical relevance.
                </p>
              </div>
            </div>
          </div>
        </section>

        <section className="padding-vert--md text--center">
          <div className="container">
            <a
              className="button button--primary button--lg"
              href="https://github.com/physical-ai-robotics/physical-ai-robotics-book"
              target="_blank"
              rel="noopener noreferrer">
              View on GitHub
            </a>
            <a
              className="button button--secondary button--lg margin-left--md"
              href="#"
              target="_blank"
              rel="noopener noreferrer">
              Deployed Site (Placeholder)
            </a>
          </div>
        </section>
      </main>
    </Layout>
  );
}

export default Home;
