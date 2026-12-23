/* S15, chapter 7: two H2 and one O2 leave the box at each step and two H2O come, until one reagent is gone.
   The numbers are in figure.yaml. The still twin is figs/S15/s15-07-box-with-a-rest.py. */
chbFigure("box-with-a-rest", (function () {
  var W = 420, H = 262, MARK = "#0F6868", R = 11;

  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 78%, var(--ink, #1a1a1a))"'; }
  function text(x, y, s, more) { return '<text class="lab" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="middle"' + (more || "") + ">" + s + "</text>"; }
  function ball(x, y, r, el) {
    return '<circle cx="' + x.toFixed(1) + '" cy="' + y.toFixed(1) + '" r="' + r.toFixed(1) + '" fill="' + (el === "O" ? "#C30503" : "#FFFFFF") + '" stroke="#1F2328" stroke-width="0.8"/>'
      + (el === "O" ? '<circle cx="' + x.toFixed(1) + '" cy="' + y.toFixed(1) + '" r="' + (0.28 * r).toFixed(1) + '" fill="#FFFFFF"/>' : "");
  }
  function mol(x, y, r, name) {          // r is the radius of O, and H has 0.72 of it
    var h = 0.72 * r;
    if (name === "H2") return ball(x - 0.56 * r, y, h, "H") + ball(x + 0.56 * r, y, h, "H");
    if (name === "O2") return ball(x - 0.78 * r, y, r, "O") + ball(x + 0.78 * r, y, r, "O");
    return ball(x - 1.06 * r, y + 0.62 * r, h, "H") + ball(x + 1.06 * r, y + 0.62 * r, h, "H") + ball(x, y - 0.2 * r, r, "O");
  }
  function group(name, n, x, dx, dy, cols) {
    var out = "", i;
    for (i = 0; i < n; i++) out += mol(x + dx * (i % cols), 40 + dy * Math.floor(i / cols), R, name);
    return out;
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var done = Math.min(v.k, v.h / 2, v.o), h2 = v.h - 2 * done, o2 = v.o - done;
      return { h2: h2, o2: o2, w: 2 * done, say: h2 === 0 && o2 === 0 ? "both" : h2 === 0 ? "hydrogen" : o2 === 0 ? "oxygen" : done === 0 ? "start" : "going" };
    },
    draw: function (v, m, t) {
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], vi = t.lang === "vi", over = m.h2 === 0 || m.o2 === 0;
      function gone(x) { return '<rect fill="none" stroke-width="2" stroke-dasharray="6 4" ' + ink("stroke", MARK) + ' x="' + (x - 45) + '" y="24" width="90" height="130" rx="8"/>'; }
      function below(x, s, n) {
        return text(x, 200, s) + text(x, 222, n + (n === 0 && s !== "H\u2082O" ? (vi ? ", đã hết" : ", run out") : over && s !== "H\u2082O" ? (vi ? ", còn dư" : ", left over") : ""), n === 0 && s !== "H\u2082O" ? " " + ink("fill", MARK) : "");
      }
      out.push('<rect class="axis" fill="none" x="12" y="12" width="396" height="160" rx="4"/>');
      out.push(m.h2 ? group("H2", m.h2, 48, 42, 32, 2) : gone(70));
      out.push(m.o2 ? group("O2", m.o2, m.o2 > 1 ? 162 : 186, 50, 36, 2) : gone(186));
      out.push(group("H2O", m.w, 281, 44, 46, 3));
      out.push(below(70, "H\u2082", m.h2) + below(186, "O\u2082", m.o2) + below(325, "H\u2082O", m.w));
      out.push(text(210, 250, over ? (vi ? "phản ứng dừng lại" : "the reaction has stopped") : "2 H\u2082 + O\u2082 \u2192 2 H\u2082O"));
      return out.join("");
    },
  };
})());
