/* F4, chapter 9: two groups on a chain of four carbons, the ladder of the groups, and the name. The words are in figure.yaml. The
   still twin is figs/F4/f4-09-ladder-of-groups.py. */
chbFigure("who-wins", (function () {
  var W = 460, H = 260, L = 40, CX = Math.cos(Math.PI / 6), RED = "#C2261D", BLUE = "#2563EB";
  // the steps from 1 to 8, each with its colour and the word on it
  var STEPS = [null, ["#BE123C", "acid"], ["#B45309", "ester"], ["#7C3AED", "amide"], ["#4338CA", "nitrile"], ["#A21CAF", "aldehyde"],
    ["#0F6868", "ketone"], ["#1D4ED8", "alcohol"], ["#4D7C0F", "amine"], ["#475569", "chlorine"]];
  var END = [null, 1, 3, 5, 7, 8], MIDDLE = [null, 6, 7, 8, 9];
  // front, stem and ending of the 20 names; ! stands before the part that is the ending
  var NAMES = [null,
    [null, "3-oxobutan!oic acid", "3-hydroxybutan!oic acid", "3-aminobutan!oic acid", "3-chlorobutan!oic acid"],
    [null, "3-oxobutan!amide", "3-hydroxybutan!amide", "3-aminobutan!amide", "3-chlorobutan!amide"],
    [null, "3-oxobutan!al", "3-hydroxybutan!al", "3-aminobutan!al", "3-chlorobutan!al"],
    [null, "4-hydroxybutan!-2-one", "butane!-1,3-diol", "3-aminobutan!-1-ol", "3-chlorobutan!-1-ol"],
    [null, "4-aminobutan!-2-one", "4-aminobutan!-2-ol", "butane!-1,3-diamine", "3-chlorobutan!-1-amine"]];

  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 76%, var(--ink, #1a1a1a))"'; }
  function line(p, q, more) {
    return "<line " + more + ' x1="' + p[0].toFixed(1) + '" y1="' + p[1].toFixed(1) + '" x2="' + q[0].toFixed(1) + '" y2="' + q[1].toFixed(1) + '"/>';
  }
  function text(p, words, hex, side, more) {
    return '<text class="lab" ' + (more || "") + ' text-anchor="' + side + '" ' + ink("fill", hex) + ' x="' + p[0].toFixed(1) + '" y="' + (p[1] + 4.5).toFixed(1) + '">' + words + "</text>";
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var a = END[v.end], b = MIDDLE[v.middle];
      return { endstep: a, middlestep: b, say: a < b ? "endwins" : a === b ? "share" : "middlewins" };
    },
    draw: function (v, m, t) {
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], x0 = 26, y0 = 150, k;
      function at(n) { return [x0 + n * L * CX, y0 - (n % 2 ? L / 2 : 0)]; }
      function bond(p, q, twice, cut) {
        var u = [(q[0] - p[0]) / L, (q[1] - p[1]) / L], e = [q[0] - cut * u[0], q[1] - cut * u[1]];
        (twice ? [-2.4, 2.4] : [0]).forEach(function (s) {
          out.push(line([p[0] - s * u[1], p[1] + s * u[0]], [e[0] - s * u[1], e[1] + s * u[0]], 'class="axis" stroke-width="1.6"'));
        });
      }
      function band(p, q, hex) { out.push(line(p, q, 'stroke-width="21" stroke-linecap="round" stroke-opacity="0.22" ' + ink("stroke", hex))); }
      function spot(p, hex) { out.push("<circle " + ink("fill", hex) + ' fill-opacity="0.22" cx="' + p[0].toFixed(1) + '" cy="' + p[1].toFixed(1) + '" r="11"/>'); }
      var b = at(1), up = [b[0], b[1] - L], c = at(3), top = [c[0], c[1] - L], side = at(4), h1 = STEPS[m.endstep][0], h2 = STEPS[m.middlestep][0];
      // the bands of the two groups
      if (v.middle === 1) band(b, up, h2); else spot(up, h2);
      if (v.end < 3) { band(c, top, h1); band(c, side, h1); } else if (v.end === 3) band(c, side, h1); else spot(side, h1);
      // the lines and the letters
      for (k = 0; k < 3; k++) bond(at(k), at(k + 1), false, 0);
      bond(b, up, v.middle === 1, 9);
      out.push(text(up, ["", "O", "OH", "NH₂", "Cl"][v.middle], v.middle < 3 ? RED : v.middle === 3 ? BLUE : "#15803D", v.middle === 1 ? "middle" : "start", v.middle === 1 ? "" : 'dx="-6"'));
      if (v.end < 3) { bond(c, top, true, 9); out.push(text(top, "O", RED, "middle")); }
      bond(c, side, v.end === 3, 9);
      out.push(text(side, ["", "OH", "NH₂", "O", "OH", "NH₂"][v.end], v.end === 2 || v.end === 5 ? BLUE : RED, v.end === 3 ? "middle" : "start", v.end === 3 ? "" : 'dx="-6"'));
      // the name, with the ending in the colour of the winner
      var part = NAMES[v.end][v.middle].split("!"), win = STEPS[Math.min(m.endstep, m.middlestep)][0];
      out.push('<text class="lab" text-anchor="middle" x="120" y="222" ' + ink("fill", "#1a1a1a") + ">" + part[0] + "<tspan font-weight=\"700\" " + ink("fill", win) + ">" + part[1] + "</tspan></text>");
      // the ladder: the steps of the two groups are full, the others are light
      for (k = 1; k < 10; k++) {
        var on = k === m.endstep || k === m.middlestep, first = k === Math.min(m.endstep, m.middlestep), y = 12 + (k - 1) * 26 + (k === 9 ? 6 : 0);
        out.push('<rect x="' + (262 + (k - 1) * 7) + '" y="' + y + '" width="' + (184 - (k - 1) * 14) + '" height="22" rx="3" ' + ink("fill", STEPS[k][0]) + ' fill-opacity="' + (first ? 0.5 : on ? 0.24 : 0.06) + '"/>');
        out.push(text([354, y + 11], STEPS[k][1], STEPS[k][0], "middle", on ? 'font-weight="700"' : 'opacity="0.6"'));
      }
      return out.join("");
    },
  };
})());
