/* A1, chapter 1: a walk with even steps over a field with stripes; see figure.yaml. */
chbFigure("plan-against-stripe", (function () {
  var W = 400, H = 170, X0 = 10, X1 = 390, LONG = 90, PERIOD = 6, WIDTH = 2, RICH = 90, POOR = 30, FIELD = 50;

  function X(m) { return X0 + (X1 - X0) * m / LONG; }
  function ink(kind, hex) { return kind + ":color-mix(in srgb, " + hex + " 78%, var(--ink, #1a1a1a))"; }
  function soil(x) { return x % PERIOD < WIDTH ? RICH : POOR; }
  function spoons(v) {
    var out = [], k;
    for (k = 0; k < 10; k++) out.push(v.first + v.step * k);
    return out;
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var rich = spoons(v).filter(function (x) { return soil(x) === RICH; }).length, mean = (rich * RICH + (10 - rich) * POOR) / 10;
      return { mean: mean, rich: rich, say: rich === 0 || rich === 10 ? "trap" : Math.abs(mean - FIELD) < 10 ? "near" : "common" };
    },
    draw: function (v, m, t) {
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], s, vi = t.lang === "vi";
      out.push('<text class="lab" x="' + X0 + '" y="20">' + (vi ? "mg/kg trong mỗi thìa" : "mg/kg in each spoon") + "</text>");
      out.push('<rect x="' + X0 + '" y="50" width="' + (X1 - X0) + '" height="58" fill="#C49A4E" fill-opacity="0.18"/>');
      for (s = 0; s < LONG; s += PERIOD) out.push('<rect x="' + t.f2(X(s)) + '" y="50" width="' + t.f2(X(WIDTH) - X0) + '" height="58" fill="#C49A4E" fill-opacity="0.85"/>');
      spoons(v).forEach(function (x, k) {
        out.push('<circle cx="' + t.f2(X(x)) + '" cy="79" r="5" fill="#1D4ED8" stroke="#ffffff" stroke-width="1.2"/>');
        out.push('<text class="num" x="' + t.f2(X(x)) + '" y="' + (k % 2 ? 44 : 34) + '" text-anchor="middle">' + soil(x) + "</text>");
      });
      [0, 30, 60, 90].forEach(function (k) {
        out.push('<line class="tick" x1="' + t.f2(X(k)) + '" y1="110" x2="' + t.f2(X(k)) + '" y2="115"/>');
        out.push('<text class="num" x="' + t.f2(X(k)) + '" y="127" text-anchor="' + (k === 0 ? "start" : k === LONG ? "end" : "middle") + '">' + k + " m</text>");
      });
      out.push('<text class="lab" x="' + X0 + '" y="156" style="' + ink("fill", m.say === "near" ? "#0F6868" : "#BE123C") + '">' + (vi ? "trung bình của mười thìa: " : "mean of the ten: ") + t.num(m.mean, 0) + "</text>");
      out.push('<text class="lab" x="' + X1 + '" y="156" text-anchor="end">' + (vi ? "cả cánh đồng: " : "the field: ") + FIELD + "</text>");
      return out.join("");
    },
  };
})());
