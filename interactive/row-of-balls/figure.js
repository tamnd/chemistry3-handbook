/* P6, chapter 8: the ten tones of a row of ten balls and eleven springs between two walls; see figure.yaml. */
chbFigure("row-of-balls", (function () {
  var W = 440, H = 270, N = 10, X0 = 30, X1 = 410, D = (X1 - X0) / (N + 1), GREY = "#6B7280", WAY = "#1D4ED8";
  function way(n, j) { return Math.sin(j * n * Math.PI / (N + 1)); }
  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var f = Math.sin(v.tone * Math.PI / (2 * N + 2)) / Math.sin(Math.PI / (2 * N + 2));
      return { frequency: f, halves: v.tone, say: v.tone === 1 ? "slow" : v.tone < 9 ? "middle" : "fast" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = [], s = Math.cos(v.moment * Math.PI / 180), i, j, x, y, p, q, d = "", spots = [];
      function line(x1, y1, x2, y2, color, wide, more) {
        out.push('<line x1="' + t.f2(x1) + '" y1="' + t.f2(y1) + '" x2="' + t.f2(x2) + '" y2="' + t.f2(y2) + '" stroke="' + color + '" stroke-width="' + wide + '"' + (more || "") + "/>");
      }
      function ball(x, y, k) {
        out.push('<circle cx="' + t.f2(x) + '" cy="' + t.f2(y) + '" r="8" fill="' + WAY + '" fill-opacity="' + k + '" stroke="' + WAY + '" stroke-width="1.4"/>');
      }
      out.push('<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>');
      // the row as it is: the balls go to the left and to the right
      out.push('<text class="lab" x="20" y="22">' + (vi ? "hàng bi: qua trái, qua phải" : "the row: to the left and to the right") + "</text>");
      line(X0, 38, X0, 82, "currentColor", 3);
      line(X1, 38, X1, 82, "currentColor", 3);
      for (j = 0; j <= N + 1; j++) spots.push(X0 + D * j + 9 * s * way(v.tone, j));
      for (j = 0; j <= N; j++) {
        p = spots[j] + (j ? 8 : 0);
        q = spots[j + 1] - (j < N ? 8 : 0);
        d = "M" + t.f2(p) + " 60";
        for (i = 0; i < 6; i++) d += "L" + t.f2(p + (q - p) * (i + 0.5) / 6) + " " + (i % 2 ? 66 : 54);
        out.push('<path d="' + d + "L" + t.f2(q) + ' 60" fill="none" stroke="' + GREY + '" stroke-width="1"/>');
      }
      for (j = 1; j <= N; j++) {
        line(X0 + D * j, 84, X0 + D * j, 92, GREY, 1);
        ball(spots[j], 60, 0.7);
      }
      // the same ways, drawn upwards and downwards
      out.push('<text class="lab" x="20" y="122">' + (vi ? "cùng các độ lệch đó, vẽ lên và xuống" : "the same ways, drawn upwards and downwards") + "</text>");
      line(X0, 190, X1, 190, GREY, 0.8, ' stroke-dasharray="4 4"');
      line(X0, 168, X0, 212, "currentColor", 3);
      line(X1, 168, X1, 212, "currentColor", 3);
      d = "";
      for (i = 0; i <= 200; i++) d += (i ? "L" : "M") + t.f2(X0 + (X1 - X0) * i / 200) + " " + t.f2(190 - 46 * s * Math.sin(v.tone * Math.PI * i / 200));
      out.push('<path d="' + d + '" fill="none" stroke="' + WAY + '" stroke-opacity="0.45" stroke-width="1.2"/>');
      for (j = 1; j <= N; j++) {
        x = X0 + D * j;
        y = 190 - 46 * s * way(v.tone, j);
        line(x, 190, x, y, WAY, 1);
        ball(x, y, 0.7);
      }
      out.push('<text class="lab" x="20" y="262">' + (vi ? "âm " : "tone ") + v.tone + "</text>");
      out.push('<text class="lab" x="420" y="262" text-anchor="end">' + (vi ? "tần số: " : "frequency: ") + t.num(m.frequency, 2) + "</text>");
      return out.join("");
    }
  };
})());
