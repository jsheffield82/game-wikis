---
title: "Sand.css"
source: "https://idleon.wiki/wiki/Sand.css"
retrieved: "2026-07-27"
---

```
.chart-container {
    position: relative;
    transform: scale(0.75);
    transform-origin: top left;
    border-radius: 8px;
}

.chart-container::before {
    content: "";
    position: absolute;
    top: -10px;
    left: -30px;
    right: -35px;
    bottom: -10px;
    background: rgba(255, 255, 255, 0.1);
    border-radius: 12px;
    z-index: -1;
    backdrop-filter: blur(2px);
    filter: blur(2px);
}

.tooltip-img {
}

.tooltip-content {
    position: absolute;
    display: none;
    top: -115%;
    padding: 5px;
    border-radius: 5px;
    z-index: 10;
}

.tooltip-img:hover .tooltip-content {
    display: block;
}
```