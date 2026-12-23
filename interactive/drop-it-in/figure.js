/* S1, chapter 6: a clear tub of water and eight things, one after the other. The next thing waits over the water until the child
   lets go. The places are those of figs/S1/s1-06-drop-it-in.py, and the depth of each thing is DEEP in figs/S1/_s1_06.py. */
chbFigure("drop-it-in", (function () {
  var W = 420, H = 250, TOP = 111, FLOOR = 237, HANG = 80;
  // name, middle of the thing, its height, and how much of the height is under water (0 = it lies on the bottom)
  var THING = [["pumpkin", 74, 60, 0.6], ["spoon", 265, 12, 0], ["apple", 273, 26, 0.75], ["stone", 132, 39, 0],
    ["board", 152, 11, 0.6], ["bottle", 218, 20, 0.12], ["ball", 311, 35, 0.15], ["bowl", 366, 28, 0.45]];

  function count(v) { return Math.round(v.things); }
  function floating(n) { return THING.slice(0, n).filter(function (t) { return t[3] > 0; }).length; }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var n = count(v), f = floating(n);
      return { floats: f, sinks: n - f, say: n ? THING[n - 1][0] : "start" };
    },
    draw: function (v) {
      var n = count(v), out = [], i;
      var tub = "M12 34L25.500 205L39 232L54.500 237H357L372.500 232L386 205L399.500 34";
      var wet = "M18 111L25.500 205L39 232L54.500 237H357L372.500 232L386 205L393.500 111Z";
      function path(d, fill, line, width) {
        out.push('<path d="' + d + '" fill="' + fill + '" stroke="' + line + '" stroke-width="' + width + '" stroke-linejoin="round" stroke-linecap="round"/>');
      }
      function oval(x, y, rx, ry, fill, line, width) {
        out.push('<ellipse cx="' + x + '" cy="' + y + '" rx="' + rx + '" ry="' + ry + '" fill="' + fill + '" stroke="' + line + '" stroke-width="' + width + '"/>');
      }
      function dots(p) { p.forEach(function (q) { oval(q[0], q[1], 1.8, 1.8, "#FFD0C8", "none", 0); }); }
      // each thing stands on the line y = 0 with its middle at x = 0
      var shape = {
        pumpkin: function () {
          [[-24, 17, 25], [24, 17, 25], [-13, 19, 29], [13, 19, 29], [0, 16, 29]].forEach(function (p) { oval(p[0], -p[2] - (p[2] < 29 ? 4 : 0), p[1], p[2], "#F08A2C", "#A6520F", 1.6); });
          path("M0 -56Q0 -66 6 -71", "none", "#2B2B33", 9);
          path("M0 -56Q0 -66 6 -71", "none", "#6F8F3A", 6);
          path("M-30 -39Q-34 -31 -31 -23", "none", "#FFD3A0", 2.6);
        },
        spoon: function () {
          path("M-8 -6H33", "none", "#46505C", 5);
          path("M-8 -6H33", "none", "#C3CAD6", 2.4);
          oval(-20, -6, 14, 6, "#C3CAD6", "#46505C", 1.6);
          path("M-28 -7Q-24 -9 -17 -9", "none", "#FFFFFF", 2);
        },
        apple: function () {
          path("M0 -25C-8 -29 -17 -25 -16 -14C-15 -4 -7 1 0 0C7 1 15 -4 16 -14C17 -25 8 -29 0 -25Z", "#D43A33", "#5E1512", 1.6);
          path("M0 -24Q-1 -29 2 -33", "none", "#6B3E1C", 2.6);
          path("M3 -29Q8 -36 15 -33Q10 -27 3 -29Z", "#3E9B5B", "#2B2B33", 1.2);
          path("M-12 -18Q-13 -14 -11 -10", "none", "#FFFFFF", 2);
        },
        stone: function () {
          path("M-35 0Q-38 -14 -26 -27Q-16 -39 4 -39Q22 -38 31 -23Q38 -10 34 0Z", "#B4B4B0", "#55554F", 1.8);
          [[-24, -10], [-12, -24], [-6, -9], [4, -30], [9, -16], [20, -24], [25, -8], [-17, -17], [14, -5]].forEach(function (p) { oval(p[0], p[1], 1.2, 1.2, "#77776F", "none", 0); });
        },
        board: function () {
          path("M-35 0V-11H35V0Z", "#DDAE74", "#7A4B22", 1.7);
          path("M-32 -4Q-16 -7 0 -4T32 -4", "none", "#B07A3C", 1);
          path("M-32 -8Q-16 -6 0 -8T32 -8", "none", "#B07A3C", 1);
        },
        bottle: function () {
          path("M-23 -2Q-26 -10 -23 -19Q-10 -21 2 -19Q9 -16 17 -14V-6Q9 -4 2 -1Q-10 1 -23 -2Z", "#F26B5E", "#8F261D", 1.7);
          path("M17 -15H22V-5H17Z", "#FFFFFF", "#8F261D", 1.5);
          dots([[-17, -14], [-17, -5], [-8, -10], [1, -14], [1, -5], [10, -10]]);
        },
        ball: function () {
          oval(0, -17.5, 17.5, 17.5, "#F26B5E", "#8F261D", 1.7);
          dots([[0, -31], [-10, -24], [0, -20], [10, -24], [-12, -13], [-5, -8], [5, -8], [12, -13]]);
        },
        bowl: function () {
          path("M-28 -24Q-24 -6 -11 -1H11Q24 -6 28 -24Z", "#C3CAD6", "#46505C", 1.7);
          oval(0, -24, 28, 5, "#A9AFAE", "#46505C", 1.7);
          path("M-18 -16L-11 -5", "none", "#FFFFFF", 2.6);
        },
      };
      function put(t, y) {
        out.push('<g transform="translate(' + t[1] + " " + y.toFixed(2) + ')">');
        shape[t[0]]();
        out.push("</g>");
      }
      out.push('<rect x="1" y="1" width="' + (W - 2) + '" height="' + (H - 2) + '" rx="12" fill="#FFFFFF" stroke="#C9B99C"/>');
      path(tub, "#FEF7DC", "none", 0);
      path(wet, "#A9DBF2", "none", 0);
      for (i = 0; i < n; i++) put(THING[i], THING[i][3] ? TOP + THING[i][3] * THING[i][2] : FLOOR - 1);
      path(wet, '#8CCBEA" opacity="0.38', "none", 0);
      path("M18 111H393.500", "none", "#4A9CC7", 2);
      path(tub, "none", "#8A6A1E", 2.4);
      path("M6 34H12M399.500 34H406", "none", "#8A6A1E", 4);
      if (n < 8) put(THING[n], HANG);
      return out.join("");
    },
  };
})());
