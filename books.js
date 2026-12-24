// Catalogue of the Under the Hood series. Add a book by appending an entry; "dir" is the folder under books/.
window.BOOKS = [
  { n: 1, dir: "01-computers-and-devices", title: "Computers and Devices Under the Hood", pages: 97,
    about: "Hardware, operating systems, files and formats, executables and runtimes, mobile and desktop apps." },
  { n: 2, dir: "02-networks-realtime-media", title: "Networks, Real-Time and Media Under the Hood", pages: 76,
    about: "Network layers, TCP, QUIC, TLS, HTTP, WebSockets, video, live streaming, WebRTC calls." },
  { n: 3, dir: "03-backend-cloud-scale", title: "Backend, Cloud and Scale Under the Hood", pages: 104,
    about: "JVM, V8, Node.js, Spring Boot, high load, files, payments, containers, AWS." },
  { n: 4, dir: "04-databases", title: "Databases Under the Hood", pages: 163,
    about: "Storage engines, MongoDB in depth, PostgreSQL in depth with real labs." },
  { n: 5, dir: "05-distributed-systems-messaging", title: "Distributed Systems and Messaging Under the Hood", pages: 60,
    about: "Delivery guarantees, Kafka, consistency, sharding, consensus, sagas, event-driven design." },
  { n: 6, dir: "06-security", title: "Security Under the Hood", pages: 52,
    about: "Cryptography, TLS, identity, OAuth, passkeys, injection, browser and server attacks, secrets, supply chain." },
  { n: 7, dir: "07-games-and-gpus", title: "Games and GPUs Under the Hood", pages: 65,
    about: "GPU architecture, shaders, rendering, ray tracing, engines, netcode, GPU computing for AI." },
  { n: 8, dir: "08-cloud-and-hosting", title: "Cloud and Hosting Under the Hood", pages: 81,
    about: "Hosting, data centres, cloud foundations, AWS and Azure in depth, Google Cloud mapping." },
  { n: 9, dir: "09-docker-and-kubernetes", title: "Docker and Kubernetes Under the Hood", pages: 51,
    about: "Namespaces, cgroups, images, Dockerfiles, Compose, Kubernetes architecture, workloads, networking, scaling." },
  { n: 10, dir: "10-data-engineering", title: "Data Engineering Under the Hood", pages: 241,
    about: "Storage, Spark, streaming, CDC, dbt, pipelines for any load, quality, governance, lakehouses, projects." },
  { n: 11, dir: "11-ai-and-ml-engineering", title: "AI and ML Engineering Under the Hood", pages: 214,
    about: "Classical ML, deep learning, LLMs, RAG, agents, evaluation, security, MLOps, two full projects." },
  { n: 12, dir: "12-system-design", title: "System Design Under the Hood", pages: 177,
    about: "Numbers, building blocks with real simulations, reliability, and 20 real systems designed end to end." },
  { n: 13, dir: "13-software-design-and-testing", title: "Software Design and Testing Under the Hood", pages: 121,
    about: "Coupling, SOLID, patterns, hexagonal and DDD, refactoring and legacy code, and the full testing stack with real runs." },
];
// Books being written: shown greyed out until their folder exists.
window.PLANNED = [
  { n: 14, title: "Algorithms, Data Structures and Complexity (Java and JavaScript)", about: "Every core structure and algorithm, side by side in Java and JavaScript, with complexity analysis." },
  { n: 15, title: "Statistics and Probability for Data Science", about: "Probability, distributions, inference, testing, regression, Bayesian methods, experiments." },
];
