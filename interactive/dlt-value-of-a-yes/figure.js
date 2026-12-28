/* T3, chapter 9: the worth of a yes and of a no, as finds, clears and how rare harm is all change. See figure.yaml. */
chbFigure("dlt-value-of-a-yes", (function () {
  var W = 460, H = 240, X = 92, FULL = 330, RIGHT = "#0F6868", GREY = "#6B7280", WRONG = "#BE123C";
  function ink(hex) { return "color-mix(in srgb, " + hex + " 78%, var(--ink, #1a1a1a))"; }
  function text(x, y, s, anchor, hex) {
    return '<text class="lab" x="' + x + '" y="' + y + '" text-anchor="' + anchor + '" style="' + (hex ? "fill:" + ink(hex) + ";" : "") + '">' + s + "</text>";
  }
  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var s = v.rare / 100, f = v.finds / 100, cl = v.clears / 100;
      var ppv = f * s / (f * s + (1 - cl) * (1 - s));
      var npv = cl * (1 - s) / (cl * (1 - s) + (1 - f) * s);
      var y = Math.round(100 * ppv), n = Math.round(100 * npv);
      return { yesworth: y, noworth: n, say: y < 40 ? "weak" : y < 70 ? "fair" : "strong" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", h = 30;
      var out = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>';
      function bar(y, share, head, rlab, wlab) {
        var w = share / 100 * FULL;
        var o = text(X, y - 12, head, "start");
        o += '<rect x="' + X + '" y="' + y + '" width="' + t.f2(w) + '" height="' + h + '" style="fill:' + RIGHT + ';fill-opacity:.35;stroke:' + ink(RIGHT) + '"/>';
        o += '<rect x="' + t.f2(X + w) + '" y="' + y + '" width="' + t.f2(FULL - w) + '" height="' + h + '" style="fill:' + GREY + ';fill-opacity:.35;stroke:' + ink(GREY) + '"/>';
        o += text(X + w / 2, y + 20, Math.round(share), "middle", RIGHT);
        o += text(X + (w + FULL) / 2, y + 20, 100 - Math.round(share), "middle", null);
        o += text(X + w / 2, y + h + 16, rlab, "middle", RIGHT);
        return o + text(X + (w + FULL) / 2, y + h + 16, wlab, "middle", WRONG);
      }
      out += bar(60, m.yesworth, vi ? "trong 100 nó gọi là có hại" : "of 100 it calls harmful", vi ? "thật sự có hại" : "truly harmful", vi ? "báo động giả" : "false alarm");
      out += bar(150, m.noworth, vi ? "trong 100 nó gọi là an toàn" : "of 100 it calls safe", vi ? "thật sự an toàn" : "truly safe", vi ? "bỏ sót" : "missed");
      return out;
    }
  };
})());
