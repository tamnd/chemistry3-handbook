/* M1, chapter 1: a window on a piece of polypropylene, and the chain that copies of its content build. See figure.yaml. */
chbFigure("btl-slide-the-window", (function () {
  var W = 460, H = 262, CORNERS = 12, X0 = 32, STEP = 36, RISE = 20, BLUE = "#1D4ED8", OCHRE = "#A16207";

  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 78%, var(--ink, #1a1a1a))"'; }
  function text(c, x, y, s, anchor) { return '<text class="' + c + '" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (anchor || "middle") + '">' + s + "</text>"; }
  function branch(k) { return k % 2 === 1; }                 // the chain: every second corner bears a CH3 group

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var n = 0, k, same = true;
      for (k = 0; k < v.size; k++) if (branch(v.start + k)) n++;
      for (k = 0; k < CORNERS; k++) if (branch(v.start + k % v.size) !== branch(v.start + k)) same = false;
      return { corners: v.size, branches: n, say: !same ? "wrong" : v.size === 2 ? "unit" : "twice" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", f2 = t.f2, out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
      function x(k) { return X0 + STEP * k; }
      function row(y, first, has, colour) {
        var k, up, d = "";
        function py(j) { return y + ((first + j) % 2 ? -RISE / 2 : RISE / 2); }
        d = "M" + f2(x(0) - STEP / 2) + " " + f2(y);
        for (k = 0; k < CORNERS; k++) d += "L" + f2(x(k)) + " " + f2(py(k));
        d += "L" + f2(x(CORNERS - 1) + STEP / 2) + " " + f2(y);
        out.push('<path d="' + d + '" fill="none" stroke-width="2.2" stroke-linejoin="round" ' + ink("stroke", colour) + "/>");
        for (k = 0; k < CORNERS; k++) if (has(k)) {
          up = (first + k) % 2 ? -1 : 1;
          out.push('<line x1="' + f2(x(k)) + '" y1="' + f2(py(k)) + '" x2="' + f2(x(k)) + '" y2="' + f2(py(k) + up * 22) + '" stroke-width="2.2" ' + ink("stroke", colour) + "/>");
        }
      }
      out.push(text("lab", 12, 18, vi ? "một đoạn polypropylene" : "a piece of polypropylene", "start"));
      out.push('<rect x="' + f2(x(v.start) - STEP / 2) + '" y="30" width="' + f2(STEP * v.size) + '" height="72" rx="4" fill="' + BLUE + '" fill-opacity="0.16" stroke-width="1.6" ' + ink("stroke", BLUE) + "/>");
      row(76, 0, branch, "#111827");
      out.push(text("lab", 12, 140, vi ? "các bản sao của phần trong khung, nối tiếp nhau" : "copies of the piece in the window, one behind the other", "start"));
      for (var k = 0; k < CORNERS; k += v.size) {
        var end = Math.min(CORNERS, k + v.size);
        out.push('<rect x="' + f2(x(k) - STEP / 2) + '" y="152" width="' + f2(STEP * (end - k)) + '" height="92" fill="' + (m.say === "wrong" ? OCHRE : BLUE) + '" fill-opacity="' + ((k / v.size) % 2 ? 0.07 : 0.18) + '"/>');
      }
      row(198, v.start, function (j) { return branch(v.start + j % v.size); }, m.say === "wrong" ? OCHRE : BLUE);
      return out.join("");
    },
  };
})());
