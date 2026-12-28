/* E4, Chapter 9: the loop of the silicate thermostat with its signs, and how the loss runs after a new gain from the volcanoes. See figure.yaml. */
chbFigure("wea-slow-thermostat", (function () {
  var X0 = 48, X1 = 450, Y0 = 310, Y1 = 160, TOP = 500, TAU = 100, GREY = "#6B7280", HOT = "#BE123C", ROCK = "#2F6C9C", PLUS = "#0F6868";
  function ink(kind, hex) { return kind + ":color-mix(in srgb, " + hex + " 78%, var(--ink, #1a1a1a))"; }
  function f1(x) { return x.toFixed(1); }
  function text(x, y, words, more) { return '<text class="num" x="' + f1(x) + '" y="' + f1(y) + '" ' + (more || "") + ">" + words + "</text>"; }
  function loss(volcano, time) { return volcano - (volcano - 1) * Math.exp(-time / TAU); }
  return {
    view: "0 0 476 360",
    model: function (v) {
      var w = loss(v.volcano, v.time), way = 100 * (1 - Math.exp(-v.time / TAU));
      return { weather: w, gap: v.volcano - w, say: v.volcano === 1 ? "steady" : v.time === 0 ? "start" : way >= 95 ? "near" : v.volcano > 1 ? "more" : "less" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = '<rect class="bg" x="0" y="0" width="476" height="360"/>', k, y, pts = [];
      function box(x, w, words, colour) {
        return '<rect x="' + x + '" y="18" width="' + w + '" height="34" rx="6" fill-opacity="0.14" stroke-width="1.3" style="' + ink("fill", colour) + ";" + ink("stroke", colour) + '"/>' + text(x + w / 2, 40, words, 'text-anchor="middle"');
      }
      function tip(x, yy, a) { return '<path d="M0 0 L-9 -4.5 L-9 4.5 Z" transform="translate(' + f1(x) + " " + f1(yy) + ") rotate(" + a + ')" fill="' + GREY + '"/>'; }
      function sign(x, yy, minus) {
        var c = minus ? HOT : PLUS;
        return '<circle class="bg" cx="' + x + '" cy="' + yy + '" r="9"/><circle cx="' + x + '" cy="' + yy + '" r="9" fill="none" stroke-width="1.3" style="' + ink("stroke", c) + '"/><path d="M' + (x - 5) + " " + yy + "h10" + (minus ? "" : "M" + x + " " + (yy - 5) + "v10") + '" stroke-width="2" style="' + ink("stroke", c) + '"/>';
      }
      function px(u) { return X0 + (X1 - X0) * u / TOP; }
      function py(w) { return Y0 - (Y0 - Y1) * w / 2; }
      out += box(14, 92, vi ? "CO₂" : "CO₂", GREY) + box(166, 122, vi ? "nóng và mưa" : "warmth, rain", "#B45309") + box(348, 114, vi ? "phong hóa" : "weathering", ROCK);
      out += '<path d="M108 35H164M290 35H346M405 54V84H60V56" fill="none" stroke="' + GREY + '" stroke-width="1.8"/>' + tip(164, 35, 0) + tip(346, 35, 0) + tip(60, 54, -90);
      out += sign(134, 35, false) + sign(316, 35, false) + sign(232, 84, true);
      for (k = 0; k <= 2; k += 0.5) {
        y = py(k);
        out += '<line x1="' + X0 + '" y1="' + f1(y) + '" x2="' + X1 + '" y2="' + f1(y) + '" stroke="' + GREY + '" stroke-opacity="0.35" stroke-width="1"/>' + text(X0 - 6, y + 4, t.num(k, 1), 'text-anchor="end"');
      }
      for (k = 0; k <= TOP; k += 100) { out += text(px(k), Y0 + 18, k, 'text-anchor="middle"'); }
      for (k = 0; k <= 200; k++) pts.push(f1(px(TOP * k / 200)) + "," + f1(py(loss(v.volcano, TOP * k / 200))));
      out += '<line x1="' + X0 + '" y1="' + f1(py(v.volcano)) + '" x2="' + X1 + '" y2="' + f1(py(v.volcano)) + '" stroke-width="2.2" stroke-dasharray="7 4" style="' + ink("stroke", HOT) + '"/>';
      out += '<polyline points="' + pts.join(" ") + '" fill="none" stroke-width="2.6" style="' + ink("stroke", ROCK) + '"/>';
      out += '<circle cx="' + f1(px(v.time)) + '" cy="' + f1(py(m.weather)) + '" r="5.5" style="' + ink("fill", ROCK) + '"/>';
      out += text(X0, 122, vi ? "- - thêm từ núi lửa" : "- - gain from volcanoes", 'style="' + ink("fill", HOT) + '"') + text(X1, 122, vi ? "mất do phong hóa" : "loss by weathering", 'text-anchor="end" style="' + ink("fill", ROCK) + '"');
      return out + text(X0 - 30, 144, vi ? "so với trước, lần" : "times the old flow") + text(X1, Y0 + 38, vi ? "nghìn năm" : "thousand years", 'text-anchor="end"');
    }
  };
})());
