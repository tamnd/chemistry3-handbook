/* I1, chapter 2: the valley of rock salt for a push with an exponent that the reader chooses. See figure.yaml. */
chbFigure("valley-in-a-crystal", (function () {
  var W = 440, H = 270, PULL = "#1D4ED8", PUSH = "#B3471B", MARK = "#0F6868", R0 = 282.01, A = 860.957934665;
  var X0 = 58, X1 = 428, TOP = 16, FOOT = 236, LEFT = 220, RIGHT = 470, HIGH = 100, LOW = -900;
  function ink(kind, hex) { return kind + ":color-mix(in srgb, " + hex + " 78%, var(--ink, #1a1a1a))"; }
  function word(x, y, s, at, cls) { return '<text class="' + (cls || "lab") + '" text-anchor="' + (at || "start") + '" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '">' + s + "</text>"; }
  function X(r) { return X0 + (X1 - X0) * (r - LEFT) / (RIGHT - LEFT); }
  function Y(e) { return TOP + (FOOT - TOP) * (HIGH - e) / (HIGH - LOW); }
  function energy(r, n) { var q = R0 / r; return A * (-q + Math.pow(q, n) / n); }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var e = energy(v.r, v.n);
      return { e: e, cost: e + A * (1 - 1 / v.n), say: Math.abs(v.r - R0) <= 2 ? "rest" : v.r < R0 ? "out" : "in" };
    },
    draw: function (v, m, t) {
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], i, p = [], q = [], e, r;
      for (i = -800; i <= 0; i += 200) {
        out.push('<line class="grid" x1="' + X0 + '" y1="' + Y(i).toFixed(1) + '" x2="' + X1 + '" y2="' + Y(i).toFixed(1) + '"/>');
        out.push(word(X0 - 6, Y(i) + 4, (i ? "−" : "") + Math.abs(i), "end", "num"));
      }
      for (i = 250; i <= 450; i += 50) out.push(word(X(i), FOOT + 15, String(i), "middle", "num"));
      out.push(word(8, 12, "kJ/mol", "start", "num"), word(X1, FOOT + 29, "pm", "end", "num"));
      for (r = LEFT; r <= RIGHT; r += 1) {
        e = energy(r, v.n);
        if (e <= HIGH) p.push(X(r).toFixed(1) + "," + Y(e).toFixed(1));
        e = -A * R0 / r;
        if (e >= LOW) q.push(X(r).toFixed(1) + "," + Y(e).toFixed(1));
      }
      out.push('<polyline points="' + q.join(" ") + '" style="fill:none;stroke-width:1.4;stroke-dasharray:5 4;' + ink("stroke", PULL) + '"/>');
      out.push(word(X(405), Y(-A * R0 / 405) + 22, t.lang === "vi" ? "chỉ có lực hút" : "the pull by itself", "middle"));
      out.push('<polyline points="' + p.join(" ") + '" style="fill:none;stroke-width:2.8;' + ink("stroke", MARK) + '"/>');
      var x = X(v.r), y = Y(Math.min(HIGH, m.e)), to = m.say === "out" ? 1 : m.say === "in" ? -1 : 0;
      out.push('<line class="grid" x1="' + X(R0).toFixed(1) + '" y1="' + TOP + '" x2="' + X(R0).toFixed(1) + '" y2="' + FOOT + '"/>');
      if (to) {
        out.push('<line x1="' + x.toFixed(1) + '" y1="' + (y - 14).toFixed(1) + '" x2="' + (x + to * 24).toFixed(1) + '" y2="' + (y - 14).toFixed(1) + '" style="stroke-width:3;' + ink("stroke", to > 0 ? PUSH : PULL) + '"/>');
        out.push('<polygon points="' + (x + to * 33).toFixed(1) + "," + (y - 14).toFixed(1) + " " + (x + to * 23).toFixed(1) + "," + (y - 19).toFixed(1) + " " + (x + to * 23).toFixed(1) + "," + (y - 9).toFixed(1) + '" style="stroke:none;' + ink("fill", to > 0 ? PUSH : PULL) + '"/>');
      }
      out.push('<circle cx="' + x.toFixed(1) + '" cy="' + y.toFixed(1) + '" r="6" style="stroke:var(--ink, #1a1a1a);stroke-width:1.2;' + ink("fill", MARK) + '"/>');
      return out.join("");
    }
  };
})());
