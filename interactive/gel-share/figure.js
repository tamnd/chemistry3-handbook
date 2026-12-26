/* M1, chapter 6: the share of the net for units with three equal arms, and what is still loose. The still twin is figs/M1/m1-06-gel-share.py. */
chbFigure("gel-share", (function () {
  var W = 440, H = 330, X0 = 52, X1 = 420, Y0 = 210, HIGH = 160;
  var BLUE = "#1D4ED8", BROWN = "#C2410C", RED = "#BE123C", GREY = "#6B7280";
  function f1(q) { return q.toFixed(1); }
  function ink(kind, hex) { return 'style="' + kind + ":color-mix(in srgb, " + hex + ' 78%, var(--ink, #1a1a1a))"'; }
  function text(c, x, y, s, at, hex) {
    return '<text class="' + c + '" x="' + f1(x) + '" y="' + f1(y) + '" text-anchor="' + (at || "middle") + '"' + (hex ? " " + ink("fill", hex) : "") + ">" + s + "</text>";
  }
  function loose(p) { return p <= 0.5 ? 1 : Math.pow((1 - p) / p, 3); }
  function X(p) { return X0 + (X1 - X0) * (p - 0.3) / 0.7; }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var p = v.done / 100, w = loose(p);
      return { net: 100 * (1 - w), loose: 100 * w, free: 100 - v.done, say: v.done < 50 ? "liquid" : v.done === 50 ? "point" : w > 0.01 ? "both" : "net" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", p = v.done / 100, out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], pts = [], k, wide = X1 - X0, cut = X0 + wide * m.net / 100;
      out.push(text("lab", 6, 22, vi ? "phần khối lượng nằm trong lưới, %" : "share of the mass in the net, percent", "start"));
      [0, 25, 50, 75, 100].forEach(function (q) { out.push(text("num", X0 - 6, Y0 - HIGH * q / 100 + 4, String(q), "end")); });
      for (k = 0; k <= 140; k++) pts.push(f1(X(0.3 + k / 200)) + "," + f1(Y0 - HIGH * (1 - loose(0.3 + k / 200))));
      out.push('<line stroke-width="1.3" stroke-dasharray="2 3" x1="' + f1(X(0.5)) + '" y1="' + Y0 + '" x2="' + f1(X(0.5)) + '" y2="' + (Y0 - HIGH) + '" ' + ink("stroke", RED) + "/>");
      out.push(text("lab", X(0.5) - 6, Y0 - HIGH + 10, vi ? "điểm gel" : "gel point", "end", RED));
      out.push('<polyline fill="none" stroke-width="2.4" points="' + pts.join(" ") + '" ' + ink("stroke", BLUE) + "/>");
      out.push('<line class="axis" x1="' + X0 + '" y1="' + Y0 + '" x2="' + X1 + '" y2="' + Y0 + '"/>');
      for (k = 3; k <= 10; k++) out.push(text("num", X(k / 10), Y0 + 14, t.num(k / 10, 1)));
      out.push(text("lab", (X0 + X1) / 2, Y0 + 32, vi ? "độ chuyển hoá của các tay" : "conversion of the arms"));
      out.push('<circle cx="' + f1(X(p)) + '" cy="' + f1(Y0 - HIGH * m.net / 100) + '" r="5.5" ' + ink("fill", BROWN) + "/>");
      out.push('<rect x="' + X0 + '" y="272" width="' + f1(cut - X0) + '" height="20" ' + ink("fill", BLUE) + "/>");
      out.push('<rect x="' + f1(cut) + '" y="272" width="' + f1(X1 - cut) + '" height="20" fill-opacity="0.35" ' + ink("fill", GREY) + "/>");
      out.push(text("lab", X0, 310, (vi ? "trong lưới: " : "in the net: ") + t.num(m.net, 1) + " %", "start", BLUE));
      out.push(text("lab", X1, 310, (vi ? "còn rời: " : "loose: ") + t.num(m.loose, 1) + " %", "end"));
      return out.join("");
    },
  };
})());
