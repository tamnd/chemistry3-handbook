/* B1, chapter 2: the share of a group that has given its proton away, against the pH; see figure.yaml. */
chbFigure("slide-the-pka", (function () {
  var W = 440, H = 250, X0 = 44, X1 = 300, Y0 = 200, Y1 = 30, LINE = "#0F6868", KEPT = "#B45309";
  function share(ph, pka) { return 1 / (1 + Math.pow(10, pka - ph)); }
  function X(p) { return X0 + (X1 - X0) * p / 14; }
  function Y(s) { return Y0 - (Y0 - Y1) * s; }
  function text(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (anchor || "middle") + '">' + s + "</text>";
  }
  function seg(c, a, b, d, e) {
    return '<line class="' + c + '" x1="' + a.toFixed(2) + '" y1="' + b.toFixed(2) + '" x2="' + d.toFixed(2) + '" y2="' + e.toFixed(2) + '"/>';
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var s = share(v.ph, v.pka), d = v.ph - v.pka;
      return { share: s, distance: d, say: d > 1.0001 ? "gone" : d < -1.0001 ? "kept" : "both" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], pts = [], i, given = Math.round(100 * m.share);
      for (i = 0; i <= 4; i++) {
        out.push(seg("grid", X0, Y(i / 4), X1, Y(i / 4)));
        out.push(text("num", X0 - 6, Y(i / 4) + 3.5, t.num(i / 4, i % 2 ? 2 : i === 2 ? 1 : 0), "end"));
      }
      for (i = 0; i <= 14; i += 2) out.push(seg("axis", X(i), Y0, X(i), Y0 + 4), text("num", X(i), Y0 + 16, i));
      out.push(seg("axis", X0, Y0, X1, Y0), seg("axis", X0, Y0, X0, Y1));
      out.push(text("lab", (X0 + X1) / 2, Y0 + 34, "pH"));
      out.push(text("lab", 8, 16, vi ? "phần đã nhường proton" : "share that has given its proton away", "start"));
      for (i = 0; i <= 280; i++) pts.push(t.f2(X(i / 20)) + "," + t.f2(Y(share(i / 20, v.pka))));
      out.push('<polyline fill="none" stroke="' + LINE + '" stroke-width="2.4" points="' + pts.join(" ") + '"/>');
      out.push(seg("alt", X(v.ph), Y0, X(v.ph), Y1));
      out.push('<circle fill="none" stroke="currentColor" stroke-width="1.6" r="5" cx="' + t.f2(X(v.pka)) + '" cy="' + t.f2(Y(0.5)) + '"/>');
      out.push('<circle fill="currentColor" r="4.5" cx="' + t.f2(X(v.ph)) + '" cy="' + t.f2(Y(m.share)) + '"/>');
      // a hundred groups
      for (i = 0; i < 100; i++) {
        out.push('<circle r="4.2" cx="' + (326 + 11 * (i % 10)) + '" cy="' + (60 + 11 * Math.floor(i / 10)) + '" fill="' + (i < given ? "none" : KEPT) + '" stroke="' + (i < given ? "currentColor" : KEPT) + '" stroke-width="1"/>');
      }
      out.push(text("num", 375, 40, vi ? "một trăm nhóm" : "a hundred groups"));
      out.push(text("num", 375, 184, vi ? "tô đậm: còn proton" : "filled: with the proton"));
      return out.join("");
    }
  };
})());
