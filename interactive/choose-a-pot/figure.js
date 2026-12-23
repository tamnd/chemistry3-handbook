/* S2, chapter 3: five pots of clear plastic, one cup of water, and the ice that keeps the shape of its pot. The outlines are those of
   figs/S2/_s2_03.py: bowl, box and cup from the front, star and heart from on top. */
chbFigure("choose-a-pot", (function () {
  var FRONT = {
    bowl: [[-1.2, 1.15], [-1.16, 0.86], [-1.01, 0.54], [-0.76, 0.27], [-0.45, 0.08], [-0.11, 0], [0.11, 0], [0.45, 0.08], [0.76, 0.27], [1.01, 0.54], [1.16, 0.86], [1.2, 1.15]],
    box: [[-1.5, 0.95], [-1.42, 0], [1.42, 0], [1.5, 0.95]],
    cup: [[-0.56, 2.2], [-0.46, 0], [0.46, 0], [0.56, 2.2]],
  };
  var LEVEL = { bowl: 0.72, box: 0.6, cup: 1.6 };
  var HALF = {                                                // the right half of the two flat pans, from the top to the foot
    star: [[0, 0.89], [0.05, 0.87], [0.11, 0.82], [0.22, 0.64], [0.36, 0.49], [0.54, 0.41], [0.74, 0.36], [0.85, 0.28], [0.85, 0.22], [0.74, 0.07], [0.62, -0.1], [0.56, -0.28], [0.55, -0.39], [0.57, -0.6], [0.52, -0.72], [0.47, -0.74], [0.39, -0.73], [0.2, -0.64], [0, -0.61]],
    heart: [[0, 0.33], [0.03, 0.44], [0.12, 0.58], [0.3, 0.71], [0.53, 0.75], [0.76, 0.68], [0.94, 0.51], [1, 0.27], [0.94, 0.01], [0.76, -0.24], [0.53, -0.47], [0.3, -0.68], [0.13, -0.85], [0.05, -0.97], [0, -1.02]],
  };
  var NAMES = ["bowl", "box", "cup", "star", "heart"], SAY = ["water", "ice", "out"];

  function soft(p, closed) {                                  // a soft curve through the points
    var out = [], n = p.length, i, j, get = function (k) { return closed ? p[(k + n) % n] : p[Math.min(Math.max(k, 0), n - 1)]; };
    for (i = 0; i < (closed ? n : n - 1); i += 1) {
      for (j = 0; j < 5; j += 1) {
        out.push([0, 1].map(function (q) {
          var a = get(i - 1)[q], b = get(i)[q], c = get(i + 1)[q], d = get(i + 2)[q], t = j / 5;
          return 0.5 * (2 * b + (c - a) * t + (2 * a - 5 * b + 4 * c - d) * t * t + (3 * b - a - 3 * c + d) * t * t * t);
        }));
      }
    }
    return closed ? out : out.concat([p[n - 1]]);
  }

  function whole(kind) {
    var h = HALF[kind];
    if (!h) return kind === "bowl" ? soft(FRONT.bowl, false) : FRONT[kind];
    return soft(h.concat(h.slice(1, -1).reverse().map(function (p) { return [-p[0], p[1]]; })), true);
  }

  function below(p, y) {                                      // the part of a shape under the height y: water is flat at the top
    var out = [];
    p.forEach(function (a, i) {
      var b = p[(i + 1) % p.length];
      if (a[1] <= y) out.push(a);
      if ((a[1] < y) !== (b[1] < y)) out.push([a[0] + (b[0] - a[0]) * (y - a[1]) / (b[1] - a[1]), y]);
    });
    return out;
  }

  function path(p, x, y, s, fill, line, w, open) {
    return '<path d="M' + p.map(function (q) { return (x + s * q[0]).toFixed(1) + " " + (y - s * q[1]).toFixed(1); }).join("L") + (open ? "" : "Z") + '" fill="' + fill + '" stroke="' + line + '" stroke-width="' + w + '"/>';
  }

  function scaled(p, k, dy) { return p.map(function (q) { return [k * q[0], k * q[1] + dy]; }); }

  function pot(kind, x, y, s, what) {                         // x, y is the middle of the foot
    var p = whole(kind), full = what === "ice" ? "#D3EDF9" : "#A9DBF2", o = "";
    if (HALF[kind]) {
      y -= 1.25 * s;
      o = path(scaled(p, 1.2, -0.16), x, y, s, "#DDBE62", "#8A6A1E", 1.5) + path(scaled(p, 1.2, 0), x, y, s, "#FCEBAE", "#8A6A1E", 2);
      return o + path(p, x, y, s, what ? full : "#FFF7DA", what ? "#4A9CC7" : "#8A6A1E", 1.6);
    }
    o = path(p, x, y, s, "#FCEBAE", "none", 0);
    if (what) o += path(below(p, LEVEL[kind] * (what === "ice" ? 1.05 : 1)), x, y, s, full, "#4A9CC7", 1.6);
    return o + path(p, x, y, s, "none", "#8A6A1E", 3, true);
  }

  function ice(kind, x, y, s) {
    var p = whole(kind), d = [0.2, 0.16], k, o = "";
    if (HALF[kind]) { y -= 1.25 * s; d = [0, -0.2]; } else p = below(p, 1.05 * LEVEL[kind]);
    for (k = 8; k > 0; k -= 1) o += path(p.map(function (q) { return [q[0] + d[0] * k / 8, q[1] + d[1] * k / 8]; }), x, y, s, "#9CCBE2", "#9CCBE2", 1);
    return o + path(p, x, y, s, "#D3EDF9", "#4F9FC4", 2);
  }

  function rect(x, y, w, h, r, fill, line, sw) {
    return '<rect x="' + x + '" y="' + y + '" width="' + w + '" height="' + h + '" rx="' + r + '" fill="' + fill + '" stroke="' + line + '" stroke-width="' + sw + '"/>';
  }

  return {
    view: "0 0 540 330",
    model: function (v) { return { cups: 1, say: SAY[Math.round(v.step) - 1] }; },
    draw: function (v) {
      var n = Math.round(v.pot) - 1, k = Math.round(v.step), kind = NAMES[n], s = "", i;
      for (i = 0; i < 5; i += 1) {
        s += rect(8 + 106 * i, 6, 100, 82, 10, i === n ? "#FFF6E3" : "#FFFFFF", i === n ? "#D9662B" : "#C9B99C", i === n ? 4 : 1.5);
        s += pot(NAMES[i], 58 + 106 * i, 78, 30, null);
      }
      s += rect(8, 100, 524, 224, 12, "#FFF6E3", "#C9B99C", 1.5);
      if (k === 2) {
        s += rect(130, 108, 280, 208, 14, "#6FA6D6", "#5B6472", 2.5) + rect(146, 122, 248, 180, 8, "#CFE6F3", "#5B6472", 1.8);
        s += pot(kind, 270, 294, 70, "ice");
      } else {
        s += rect(10, 270, 520, 52, 10, "#E9BE8A", "#9A6A3A", 1.5);
        s += k === 1 ? pot(kind, 270, 296, 80, "water") : ice(kind, 150, 296, 72) + pot(kind, 392, 296, 72, null);
      }
      return '<g stroke-linejoin="round" stroke-linecap="round">' + s + "</g>";
    },
  };
})());
