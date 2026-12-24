/* E2, chapter 1: a box with a tap. Left the box with its two arrows, right the store against time; see figure.yaml. */
chbFigure("box-with-a-tap", (function () {
  var W = 460, H = 250, X0 = 190, X1 = 440, Y0 = 206, Y1 = 30, END = 60, MOST = 2000, RED = "#BE123C", TEAL = "#0F6868", GREY = "#6B7280";
  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 78%, var(--ink, #1a1a1a))"'; }
  function text(c, x, y, s, anchor) { return '<text class="' + c + '" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (anchor || "middle") + '">' + s + "</text>"; }
  function line(c, x1, y1, x2, y2, extra) {
    return "<line" + (c ? ' class="' + c + '"' : "") + ' x1="' + x1.toFixed(2) + '" y1="' + y1.toFixed(2) + '" x2="' + x2.toFixed(2) + '" y2="' + y2.toFixed(2) + '"' + (extra || "") + "/>";
  }
  function store(v, t) { var end = v.source * v.stay; return end + (500 - end) * Math.exp(-t / v.stay); }
  function px(t) { return X0 + (X1 - X0) * t / END; }
  function py(m) { return Y0 - (Y0 - Y1) * m / MOST; }
  function arrow(x, top, flow, full) {                                                                              // points down; its width is the flow
    var w = 0.32 * flow, y = top + 34;
    if (flow < 0.5) return "";
    return '<path d="M' + (x - w / 2).toFixed(1) + " " + top + "H" + (x + w / 2).toFixed(1) + "V" + (y - 12) + "H" + (x + w / 2 + 5).toFixed(1) + "L" + x + " " + y + "L" + (x - w / 2 - 5).toFixed(1) + " " + (y - 12) +
      "H" + (x - w / 2).toFixed(1) + 'Z" stroke-width="1.3" ' + ink("stroke", RED) + (full ? ' fill="' + RED + '"' : ' fill-opacity="0"') + "/>";
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var m = store(v, v.time), loss = m / v.stay, d = v.source - loss;
      return { store: m, loss: loss, end: v.source * v.stay, say: Math.abs(d) < 0.05 ? "still" : d > 0 ? "grows" : "falls" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>', d = "", k, x, top = 178 - 118 * m.store / MOST;
      out += arrow(80, 16, v.source, true) + arrow(80, 184, m.loss, false);
      out += '<rect x="30" y="' + top.toFixed(1) + '" width="100" height="' + (178 - top).toFixed(1) + '" fill="' + RED + '" fill-opacity="0.25"/>' + line("", 30, top, 130, top, ' stroke-width="1.6" ' + ink("stroke", RED));
      out += '<path fill="none" stroke-width="2" ' + ink("stroke", "#1F2328") + ' d="M30 58V178H130V58"/>';
      out += text("num", 134, 34, vi ? "vào" : "in", "start") + text("num", 134, 206, vi ? "ra" : "out", "start");
      for (k = 0; k <= MOST; k += 500) out += line(k ? "grid" : "axis", X0, py(k), X1, py(k)) + text("num", X0 - 5, py(k) + 4, t.num(k, 0), "end");
      for (k = 0; k <= END; k += 20) out += line("tick", px(k), Y0, px(k), Y0 + 4) + text("num", px(k), Y0 + 17, t.num(k, 0));
      out += line("", X0, py(m.end), X1, py(m.end), ' stroke-dasharray="5 4" stroke-width="1.2" ' + ink("stroke", GREY));
      for (k = 0; k <= END; k += 0.5) d += (d ? "L" : "M") + t.f2(px(k)) + " " + t.f2(py(store(v, k)));
      out += '<path fill="none" stroke-width="2" ' + ink("stroke", TEAL) + ' d="' + d + '"/>';
      x = px(v.time);
      out += line("", x, Y0, x, py(m.store), ' stroke-width="1" ' + ink("stroke", GREY)) + '<circle r="5" ' + ink("fill", RED) + ' cx="' + t.f2(x) + '" cy="' + t.f2(py(m.store)) + '"/>';
      return out + text("num", X0, 18, vi ? "lượng chứa" : "store", "start") + text("num", X1, 242, vi ? "năm" : "years", "end");
    },
  };
})());
