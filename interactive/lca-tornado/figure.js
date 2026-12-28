/* T3, chapter 10: the account of the shirt with one input changed at a time. See figure.yaml. */
chbFigure("lca-tornado", (function () {
  var W = 460, H = 290, X0 = 275, K = 62, MASS = "#465B73";
  var CLOTH = 0.15 * 22.31, WASH = 7.5 * 0.12 * 0.177, DRY = 7.5 * 0.50 * 0.177, WAY = 0.15 * 0.1016, END = 0.15 * 0.497, SUM = CLOTH + WASH + DRY + WAY + END;
  var ROWS = [["factor of new cloth", "hệ số vải mới", CLOTH], ["factor of the grid", "hệ số lưới điện", WASH + DRY], ["kWh in the dryer", "kWh máy sấy", DRY], ["kWh in the washing", "kWh máy giặt", WASH], ["factor of the landfill", "hệ số bãi chôn lấp", END], ["km by lorry", "km xe tải", WAY]];
  function ink(hex) { return "color-mix(in srgb, " + hex + " 78%, var(--ink, #1a1a1a))"; }
  function text(x, y, s, anchor, hex) { return '<text class="lab" x="' + x + '" y="' + y + '" text-anchor="' + anchor + '"' + (hex ? ' style="fill:' + ink(hex) + '"' : "") + ">" + s + "</text>"; }
  function decimals(s, t) {                                   // in Vietnamese a number in a label has a decimal comma
    return t.lang === "vi" ? s.replace(/>[^<>]+</g, function (w) { return w.replace(/(\d)\.(?=\d)/g, "$1,"); }) : s;
  }
  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var low = SUM - CLOTH * v.change / 100, high = SUM + CLOTH * v.change / 100;
      return { low: low, high: high, say: high < 4.5 && low >= 3.5 ? "digit" : "nodigit" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>', i, y, d;
      out += text(X0, 20, SUM.toFixed(2) + " kg CO₂e", "middle") + text(X0 - 65, 40, "−" + v.change + "%", "end") + text(X0 + 65, 40, "+" + v.change + "%", "start");
      for (i = 0; i < 6; i++) {
        y = 52 + 34 * i; d = ROWS[i][2] * v.change / 100;
        out += '<rect x="' + t.f2(X0 - d * K) + '" y="' + y + '" width="' + t.f2(2 * d * K) + '" height="22" style="fill:' + MASS + ';fill-opacity:.4;stroke:' + ink(MASS) + '"/>';
        out += text(Math.round(X0 - d * K - 5), y + 16, (SUM - d).toFixed(2), "end") + text(Math.round(X0 + d * K + 5), y + 16, (SUM + d).toFixed(2), "start");
        out += text(6, y + 16, ROWS[i][vi ? 1 : 0], "start");
      }
      out += '<path class="axis" d="M' + X0 + ' 46V252" style="stroke-width:1.6"/>';
      return decimals(out + text(6, 278, vi ? "Mỗi lần chỉ đổi một đầu vào, các đầu vào khác giữ nguyên." : "One input changes at a time, the others stand still.", "start"), t);
    }
  };
})());
