/* T1, chapter 9: one mole of methane in each second, and the share of it that reacts; see figure.yaml. */
chbFigure("enr-reaction-by-hand", (function () {
  var W = 460, H = 280, HEAT = "#C92A2A", OUT = "#8F5B00", FULL = 802.31, Y0 = 62, Y1 = 226, X0 = 316, X1 = 436;
  function text(x, y, s, side, colour) { return '<text class="num" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (side || "middle") + '" style="font-size:12px' + (colour ? ";fill:" + colour : "") + '">' + s + "</text>"; }
  function line(x1, y1, x2, y2, look) { return '<line class="axis" x1="' + x1.toFixed(1) + '" y1="' + y1.toFixed(1) + '" x2="' + x2.toFixed(1) + '" y2="' + y2.toFixed(1) + '" style="' + (look || "") + '"/>'; }
  function Y(kw) { return Y0 + (Y1 - Y0) * kw / FULL; }
  function X(share) { return X0 + (X1 - X0) * share / 100; }
  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var heat = FULL * v.share / 100;
      return { heat: heat, out: 0 - heat, left: 1 - v.share / 100, say: v.share <= 0 ? "none" : v.share >= 100 ? "all" : "part" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>', y = Y(m.heat), show = Math.round(m.heat);
      /* Left: the height of what comes in and of what leaves. */
      out += text(8, 20, vi ? "enthalpy mỗi giây, kW" : "enthalpy in each second, kW", "start") + line(48, 34, 48, Y1 + 8);
      [0, 200, 400, 600, 800].forEach(function (k) { out += line(44, Y(k), 48, Y(k)) + text(40, Y(k) + 4, (k ? "−" : "") + k, "end"); });
      out += line(58, Y0, 122, Y0, "stroke-width:3") + text(90, Y0 - 9, vi ? "đi vào" : "comes in");
      out += line(122, Y0, 248, Y0, "stroke-dasharray:3 3;stroke-opacity:0.6");
      out += line(150, Y(FULL), 248, Y(FULL), "stroke-dasharray:5 4;stroke-opacity:0.6") + text(199, Y(FULL) + 18, vi ? "nếu tất cả phản ứng" : "if all reacts");
      out += '<line x1="150" y1="' + y.toFixed(1) + '" x2="248" y2="' + y.toFixed(1) + '" stroke="' + OUT + '" stroke-width="3"/>';
      out += text(100, Math.min(y + 20, Y1 + 4), vi ? "đi ra" : "leaves", "middle", OUT) + line(122, Math.min(y + 16, Y1), 148, y, "stroke-opacity:0.4");
      if (m.heat > 60) out += '<path d="M236 ' + Y0 + " L236 " + (y - 9).toFixed(1) + '" stroke="' + HEAT + '" stroke-width="2.4" fill="none"/><path d="M236 ' + (y - 2).toFixed(1) + ' l-5 -9 l10 0 z" fill="' + HEAT + '"/>';
      if (m.heat > 200) out += text(228, (Y0 + y) / 2 + 4, show + (vi ? " kW ra" : " kW out"), "end", HEAT);
      /* Right: the heat against the share that reacts. */
      out += text(272, 20, vi ? "nhiệt đi ra, kW" : "heat that comes out, kW", "start") + line(X0, 34, X0, Y1) + line(X0, Y1, X1 + 8, Y1);
      [0, 200, 400, 600, 800].forEach(function (k) { var g = Y1 - Y(k) + Y0; out += line(X0, g, X1, g, "stroke-opacity:0.2") + text(X0 - 6, g + 4, String(k), "end"); });
      [0, 50, 100].forEach(function (k) { out += line(X(k), Y1, X(k), Y1 + 4) + text(X(k), Y1 + 18, String(k)); });
      out += '<path d="M' + X0 + " " + Y1 + " L" + X1 + " " + Y0 + '" stroke="' + HEAT + '" stroke-width="2.4" fill="none"/>';
      out += line(X(v.share), Y1, X(v.share), Y1 - y + Y0, "stroke-dasharray:3 3;stroke-opacity:0.6") + '<circle cx="' + X(v.share).toFixed(1) + '" cy="' + (Y1 - y + Y0).toFixed(1) + '" r="5" fill="' + HEAT + '"/>';
      return out + text((X0 + X1) / 2, Y1 + 38, vi ? "phần phản ứng, %" : "share that reacts, %");
    },
  };
})());
