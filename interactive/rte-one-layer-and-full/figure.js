/* M3, chapter 11: a surface with thirty places, and molecules that try one place each. See figure.yaml. */
chbFigure("rte-one-layer-and-full", (function () {
  var W = 440, H = 310, PLACES = 30, LINE = "#374151", ATOM = "#EAC899", RIM = "#8A5A2B", FREE = "#94A3B8", X0 = 46, X1 = 420, Y0 = 268, Y1 = 128;
  function sent(n) { return (5 * n + 6 * ((n * n) % 29) + 13 * ((n * n * n) % 41)) % PLACES; }      // SENT in figs/M3/_m3_11.py: the place that the molecule n tries
  function used(n) {
    var full = {}, i, count = 0;
    for (i = 0; i < n; i++) if (!full[sent(i)]) { full[sent(i)] = true; count++; }
    return { full: full, count: count };
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var count = used(v.sent).count;
      return { used: count, vain: v.sent - count, mean: PLACES * (1 - Math.pow(1 - 1 / PLACES, v.sent)), say: v.sent === 0 ? "empty" : count < 20 ? "early" : count < PLACES ? "late" : "full" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = [], full = used(v.sent).full, i, d = "", n;
      function at(a, b) { return t.f2(X0 + (X1 - X0) * a / 150) + " " + t.f2(Y0 - (Y0 - Y1) * b / 40); }
      out.push('<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>');
      out.push('<text class="lab" x="220" y="20" text-anchor="middle">' + (vi ? "một bề mặt có 30 chỗ" : "a surface with 30 places") + "</text>");
      for (i = 0; i < PLACES; i++) out.push('<circle cx="' + (24 + 28 * (i % 15)) + '" cy="' + (i < 15 ? 46 : 76) + '" r="11" fill="' + (full[i] ? ATOM : "none") + '" stroke="' + (full[i] ? RIM : FREE) + '" stroke-width="1.5"/>');
      for (i = 0; i <= 40; i += 10) {
        out.push('<path d="M' + at(0, i) + "L" + at(150, i) + '" stroke="#CBD5E1" stroke-width="' + (i ? 0.8 : 1.4) + '"/>');
        out.push('<text class="num" x="' + (X0 - 8) + '" y="' + (Y0 - (Y0 - Y1) * i / 40 + 4) + '" text-anchor="end">' + i + "</text>");
      }
      for (i = 0; i <= 150; i += 50) out.push('<text class="num" x="' + t.f2(X0 + (X1 - X0) * i / 150) + '" y="' + (Y0 + 17) + '" text-anchor="middle">' + i + "</text>");
      out.push('<text class="num" x="' + (X0 - 8) + '" y="' + (Y1 - 14) + '" text-anchor="start">' + (vi ? "số phân tử ở lại" : "molecules that stayed") + "</text>");
      out.push('<text class="num" x="' + (X0 + X1) / 2 + '" y="' + (Y0 + 34) + '" text-anchor="middle">' + (vi ? "số phân tử đã gửi đến" : "molecules that were sent") + "</text>");
      out.push('<path d="M' + at(0, 0) + "L" + at(40, 40) + '" stroke="#64748B" stroke-width="1.5" stroke-dasharray="5 4"/>');
      out.push('<text class="num" x="' + t.f2(X0 + (X1 - X0) * 44 / 150) + '" y="' + (Y1 + 12) + '" text-anchor="start">' + (vi ? "nếu tất cả ở lại" : "if all stayed") + "</text>");
      for (n = 0; n <= v.sent; n++) d += (n ? "L" : "M") + at(n, used(n).count);
      out.push('<path d="' + d + '" fill="none" stroke="#B45309" stroke-width="2.4" stroke-linejoin="round"/>');
      var p = at(v.sent, m.used).split(" ");
      out.push('<circle cx="' + p[0] + '" cy="' + p[1] + '" r="5" fill="' + LINE + '"/>');
      return out.join("");
    },
  };
})());
