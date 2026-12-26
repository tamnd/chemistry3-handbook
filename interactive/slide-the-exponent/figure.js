/* S15, chapter 1: slide along a line of lengths, one step for each power of ten. The words are in figure.yaml. The still twin is
   figs/S15/s15-01-slide-the-exponent.py. */
chbFigure("slide-the-exponent", (function () {
  var W = 400, H = 206, MARK = "#0F6868", BLUE = "#0369A1", GREEN = "#15803D", GREY = "#6B7280", RICE = "#A16207", LINE = 162;
  var NAMES = { "-10": "atom", "-7": "virus", "-4": "hair", "-2": "rice", "0": "child", "2": "field", "4": "mountain" };
  var WORDS = {
    en: { atom: "atom", virus: "virus", hair: "hair", rice: "grain of rice", child: "child", field: "football field", mountain: "highest mountain" },
    vi: { atom: "nguyên tử", virus: "virus", hair: "sợi tóc", rice: "hạt gạo", child: "em bé", field: "sân bóng đá", mountain: "ngọn núi cao nhất" },
  };
  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 78%, var(--ink, #1a1a1a))"'; }
  function text(c, x, y, s, anchor, col) {
    return '<text class="' + c + '" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (anchor || "middle") + '"' + (col ? " " + ink("fill", col) : "") + '>' + s + "</text>";
  }
  function line(c, x1, y1, x2, y2) { return '<line class="' + c + '" x1="' + x1.toFixed(1) + '" y1="' + y1.toFixed(1) + '" x2="' + x2.toFixed(1) + '" y2="' + y2.toFixed(1) + '"/>'; }
  function rect(x, y, w, h, hex, tint) {
    return '<rect x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" width="' + w.toFixed(1) + '" height="' + h.toFixed(1) + '" rx="2" fill="' + hex + '" fill-opacity="' + tint + '" stroke-width="1" ' + ink("stroke", hex) + "/>";
  }
  function X(n) { return 22 + (n + 10) * 25.4; }
  function shape(d, hex, tint, w) { return '<path d="' + d + '" fill="' + (tint ? hex : "none") + '" fill-opacity="' + (tint || 0) + '" stroke-width="' + (w || 1.6) + '" stroke-linecap="round" stroke-linejoin="round" ' + ink("stroke", hex) + "/>"; }
  function circle(x, y, r, hex, tint) { return '<circle cx="' + x + '" cy="' + y + '" r="' + r + '" fill="' + hex + '" fill-opacity="' + tint + '" stroke-width="1.6" ' + ink("stroke", hex) + "/>"; }
  function picture(name) {                                    // each thing in a frame of the same size, with its middle at (110, 66)
    var i, out = "";
    if (name === "atom") return circle(110, 66, 32, BLUE, 0.2) + circle(110, 66, 2.5, BLUE, 1);
    if (name === "virus") {
      for (i = 0; i < 6; i++) out += (i ? "L" : "M") + (110 + 30 * Math.cos(Math.PI * (i / 3 + 1 / 6))).toFixed(1) + " " + (66 + 30 * Math.sin(Math.PI * (i / 3 + 1 / 6))).toFixed(1);
      return shape(out + "Z", "#7C3AED", 0.2);
    }
    if (name === "hair") return shape("M88 100C100 70 122 70 124 32", "#78350F", 0, 6);
    if (name === "rice") return '<ellipse cx="110" cy="66" rx="34" ry="11" fill="' + RICE + '" fill-opacity="0.22" stroke-width="1.6" ' + ink("stroke", RICE) + "/>";
    if (name === "child") return circle(110, 40, 11, MARK, 0.1) + shape("M110 51V78M96 102L110 78L124 102M92 68L110 58L128 68", MARK);
    if (name === "field") return rect(70, 40, 80, 52, GREEN, 0.2) + circle(110, 66, 9, GREEN, 0) + line("grid", 110, 40, 110, 92);
    return shape("M66 98L102 34L116 50L124 44L154 98Z", GREY, 0.3);
  }
  function plain(n) {                                         // 10^n with all its zeros
    return n >= 0 ? "1" + "0".repeat(n) : "0." + "0".repeat(-n - 1) + "1";
  }
  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      return { left: Math.max(-v.step, 0), right: Math.max(v.step, 0), say: NAMES[String(v.step)] || (v.step < 0 ? "small" : "large") };
    },
    draw: function (v, m, t) {
      var out = [], words = WORDS[t.lang === "vi" ? "vi" : "en"], name = NAMES[String(v.step)], i, x, digits = plain(v.step);
      out.push('<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>');
      out.push('<rect x="60" y="22" width="100" height="88" rx="5" fill="none" stroke-width="1" ' + ink("stroke", GREY) + "/>");
      if (name) out.push(picture(name)); else out.push(text("lab", 110, 71, "?"));
      out.push(text("lab", 110, 126, name ? words[name] : "", "middle", MARK));
      out.push('<text class="lab" x="290" y="58" text-anchor="middle" ' + ink("fill", MARK) + '>10<tspan dy="-6">' + (v.step < 0 ? "\u2212" : "") + Math.abs(v.step) + '</tspan><tspan dy="6">\u00a0m</tspan></text>');
      if (t.num(0.5, 1).indexOf(",") > 0) digits = digits.replace(".", ",");
      if (v.step === 4) digits = t.lang === "vi" ? "10 000" : "10,000";
      out.push(text("lab", 290, 86, "= " + digits + " m"));
      out.push(line("axis", 14, LINE, 392, LINE));
      for (i = -10; i <= 4; i++) {
        x = X(i);
        out.push(line("axis", x, LINE - 4, x, LINE + 4) + text("num", x, LINE + 20, (i < 0 ? "\u2212" : "") + Math.abs(i)));
        if (NAMES[String(i)]) out.push('<circle cx="' + x.toFixed(1) + '" cy="' + (LINE - 11) + '" r="2.4" ' + ink("fill", GREY) + "/>");
      }
      x = X(v.step);
      out.push('<path d="M' + x.toFixed(1) + " " + (LINE - 3) + "l-6 -13h12z\" " + ink("fill", MARK) + "/>");
      out.push(text("num", 203, LINE + 38, t.lang === "vi" ? "số mũ" : "exponent"));
      return out.join("");
    },
  };
})());
