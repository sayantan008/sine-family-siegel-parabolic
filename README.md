# Siegel Disks and Parabolic Flowers in the Sine Family

Python code for plotting the dynamics of the family

```math
f_\theta(z) = e^{2\pi i \theta} \sin z .
```

Every map in this family fixes the origin, and the derivative there is $`f_\theta'(0) = e^{2\pi i \theta}`$, a point on the unit circle. What happens near the origin depends on the arithmetic of $`\theta`$:

- If $`\theta`$ is irrational of bounded type, $`f_\theta`$ is linearizable at $`0`$ and the origin is surrounded by a Siegel disk.
- If $`\theta = p/q`$ is rational, the origin is a parabolic fixed point and its basin forms a parabolic flower.

## Siegel disk, θ = (√5 − 1)/2

![Siegel disk](images/siegel_disk.png)

## Parabolic flower, θ = 1/5

![Parabolic flower](images/parabolic_flower.png)

## Method

The plane is sampled on a $`3840 \times 2160`$ grid over $`[-\pi/1.5,\; \pi/1.5] \times [-\pi/2.66,\; \pi/2.66]`$. Each point is iterated under $`f_\theta`$ until $`|f_\theta^n(z)|`$ exceeds the escape radius or the iteration limit is reached.

- Points that escape are coloured by escape time on a logarithmic scale.
- Points that never escape are coloured black. These contain the Siegel disk in the first picture and the parabolic basin in the second.

| | Siegel disk | Parabolic flower |
|---|---|---|
| $`\theta`$ | $`(\sqrt{5}-1)/2`$ | $`1/5`$ |
| Max iterations | 500 | 5000 |
| Escape radius | 100 | 50 |

The parabolic case needs many more iterations because orbits approach a parabolic fixed point only at rate $`O(1/n)`$.

## Usage

```bash
pip install -r requirements.txt
python siegel_disk.py
python parabolic_flower.py
```

Images are written to the `images/` folder. To try a different rational angle, change `p` and `q` in `parabolic_flower.py`.

## Author

Sayantan Chakraborty
