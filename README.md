# Retro Space Invaders Engine

A 2D object-oriented arcade game engine written in Python using native Turtle vector graphics that handles real-time spatial transformations, bounding matrix constraints, and manual thread render flushing.

## 🚀 Architectural Design & Math Controls
* **Manual Frame Buffering Loop:** Disables automatic asset refreshes using `screen.tracer(0)`. This allows the main execution loop to synchronize positional update calculations before cleanly flushing the visual frames to prevent tearing.
* **Vector Transformation Matrices:** Tracks separate lists of active multi-coordinate entity objects. When an invader intersects the horizontal perimeter bounds ($\pm340$ pixels), the loop executes an alignment flip ($V_x = V_x \cdot -1$) and steps down the vertical axis.
* **Euclidean Distance Collisions:** Implements real-time collision validation thresholds between independent actor coordinates by computing continuous Euclidean distance offsets:
  $$d = \sqrt{(x_2 - x_1)^2 + (y_2 - y_1)^2}$$

## 🛠️ Software Stack
* **Language Environment:** Python 3.x
* **Core Subsystems:** Built-in Turtle Graphics Layer, Native Math Module
