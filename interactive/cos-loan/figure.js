/* T1, chapter 12: what a loan costs in each year, against its years; see figure.yaml. */
chbFigure("cos-loan", (function () {
  var W = 460, H = 262, X0 = 48, X1 = 440, Y0 = 214, Y1 = 34, TOP = 60, BLUE = "#465B73", GREY = "#6B7280", RED = "#B91C1C";
  function share(i, n) { return i === 0 ? 100 / n : 100 * i / (1 - Math.pow(1 + i, -n)); }
  function x(n) { return X0 + (X1 - X0) * n / 40; }
  function y(s) { return Y0 - (Y0 - Y1) * s / TOP; }
  function text(u, v, s, anchor, colour) {
    return '<text class="num" x="' + u.toFixed(1) + '" y="' + v.toFixed(1) + '" text-anchor="' + anchor + '"' + (colour ? ' style="fill:' + colour + '"' : "") + ">" + s + "</text>";
  }
  function line(a, b, c, d, colour, width) {
    return '<path d="M' + a.toFixed(1) + " " + b.toFixed(1) + "L" + c.toFixed(1) + " " + d.toFixed(1) + '" fill="none" stroke="' + colour + '" stroke-width="' + width + '"/>';
  }
  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var s = share(v.rate / 100, v.years);
      return { share: s, all: s * v.years, say: v.rate === 0 ? "none" : s * v.years > 200 ? "more" : "less" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>', k, n, d = "";
      for (k = 0; k <= 60; k += 20) out += line(X0, y(k), X1, y(k), "#D1D5DB", 1) + text(X0 - 7, y(k) + 4, k, "end");
      for (k = 0; k <= 40; k += 10) out += line(x(k), Y0, x(k), Y0 + 5, GREY, 1) + text(x(k), Y0 + 19, k, "middle");
      out += line(X0, Y0, X1, Y0, GREY, 1.4) + line(X0, Y0, X0, Y1 - 8, GREY, 1.4);
      out += text(X0 - 32, 16, vi ? "trả mỗi năm, phần trăm của giá" : "paid in each year, percent of the price", "start");
      out += text((X0 + X1) / 2, Y0 + 39, vi ? "số năm vay" : "years of the loan", "middle");
      out += line(X0, y(v.rate), X1, y(v.rate), RED, 1.6);
      for (n = 1; n <= 40; n += 0.25) {
        var s = share(v.rate / 100, n);
        if (s <= TOP) d += (d ? "L" : "M") + x(n).toFixed(1) + " " + y(s).toFixed(1);
      }
      out += '<path d="' + d + '" fill="none" stroke="' + BLUE + '" stroke-width="2.6"/>';
      out += line(x(v.years), Y0, x(v.years), y(m.share), BLUE, 1);
      out += '<circle cx="' + x(v.years).toFixed(1) + '" cy="' + y(m.share).toFixed(1) + '" r="5.5" fill="' + BLUE + '"/>';
      out += text(Math.min(Math.max(x(v.years), X0 + 40), X1 - 40) + (v.years < 8 ? 24 : 0), y(m.share) - 12, t.num(m.share, 1), "middle", BLUE);
      return out + text(X1, 52, (vi ? "đường đỏ: lãi suất, " : "red line: the rate, ") + t.num(v.rate, 0), "end", RED);
    },
  };
})());
