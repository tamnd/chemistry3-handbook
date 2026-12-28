---
title: Tóm tắt
source: content/M2-solid-state-chemistry/06-what-holds-salt-together/summary.md
source_hash: 339bf0d9
translator: agent:vi-2026-12
reviewed_by: ""
---

Lúc đầu, một tổng cứ nhảy mãi, còn một hạt muối chỉ có một năng lượng. Tinh thể đúng. Người ta đã cộng tổng theo những quả cầu mang điện, và không hạt muối nào là một quả cầu như thế.

::: figure fig:hld-summary {fig=m2-06-summary-holding width=1}
Lối đi qua chương. Từ một hình mẫu đến một mặt phẳng trong sáu bước.
:::

- *Mỗi hình mẫu một con số.* Hằng số Madelung biết các dấu và các tỉ số của khoảng cách, và không biết gì về kích thước (@sec:hld-belongs-to-the-pattern).
- *Thứ tự là một phần của tổng* (@def:hld-lattice-sum). Mỗi bước phải ứng với một mẩu chất không mang điện.
- *Các lớp gần như không cảm thấy nhau.* Một ion nhận 92 % lực hút từ lớp của chính nó. Mỗi bước xa thêm chỉ để lại 1,2 % (@ex:hld-layers).
- *Ba số hạng cho 1,7475* với công thức của Benson (@ex:hld-three-terms).
- *Lực đẩy suy ra từ một lần nén.* Môđun nén khối của muối cho $n = 7{,}7$ hoặc $\ell = \qty{32}{pm}$ (@der:hld-born-exponent).
- *Bốn phần của muối, tính bằng kJ/mol*: lực hút −861, lực đẩy +108, các đám mây −24, chuyển động +6. Tổng là −772, còn nhiệt cho −787 (@sec:hld-balance).
- *Một phần nhỏ có thể quyết định hình mẫu.* Các đám mây giải thích vì sao $\ce{CsCl}$ có tám hàng xóm (@sec:hld-caesium-chloride).
- *Muối tách giữa những lớp trung hoà nằm xa nhau* (@law:hld-where-it-splits). Một xentimét vuông tốn ít nhất $\qty{5.7e-5}{J}$.
- *Ba dấu hiệu cho biết hình ảnh những ion không còn đúng*: lệch nhiều, ít hàng xóm, các lớp cùng loại đối mặt nhau (@sec:hld-warning-signs).
- *Các bài thực hành.* Hai tờ giấy trượt cho đến khi muối buông ra (@lab:hld-slide-the-layers). Một bảng áp suất cho một số mũ (@lab:hld-squeeze).

## Các công thức

| Công thức | Số | Đúng khi |
| ------------------------ | ------------ | ------------------------------ |
| $E_\text{hút} = -M_\mathrm{A}C\lvert z_+z_-\rvert/r_0$ | @eq:hld-pull | các ion cư xử như những điểm có điện tích trọn vẹn |
| lực hút của một lớp $\approx 4\sqrt2\,\mathrm{e}^{-\pi\sqrt2\,h/r_0}$ | @eq:hld-layer-rule | lớp muối phẳng, $h$ ít nhất một bước, ở trên một ion |
| $M_\mathrm{A} = 12\pi\sum\operatorname{sech}^2(\frac{\pi}{2}\sqrt{i^2+j^2})$ | @eq:hld-benson | kiểu NaCl; $i$ và $j$ lẻ |
| $E = E_\text{hút}(1-\ell/r_0)$ | @eq:hld-born-mayer-bottom | lực đẩy hàm mũ, ở đáy đường cong |
| $n = 1 + 9VB/\lvert E_\text{hút}\rvert$ | @eq:hld-exponent | lực đẩy là một luỹ thừa, bỏ qua chuyển động |
| $r_0/\ell = 2 + 9VB/\lvert E_\text{hút}\rvert$ | @eq:hld-length | lực đẩy hàm mũ, bỏ qua chuyển động |

## Kí hiệu

| Kí hiệu | Ý nghĩa và đơn vị | Ở đâu |
| ------------ | -------------------------------------------- | ------------ |
| $M_\mathrm{A}$ | hằng số Madelung, không có đơn vị | @sec:hld-belongs-to-the-pattern |
| $C$ | 138 935 kJ pm/mol, lực hút của một mol cặp ion nhân với khoảng cách của chúng | @sec:hld-belongs-to-the-pattern |
| $r_0$ | khoảng cách ngắn nhất giữa hai ion trái dấu, pm | @sec:hld-belongs-to-the-pattern |
| $h$ | độ cao trên một lớp, pm | @sec:hld-layer-by-layer |
| $n$ | số mũ Born, không có đơn vị | @sec:hld-two-shapes |
| $\ell$ | độ dài mà trên đó lực đẩy giảm còn 37 %, pm | @sec:hld-two-shapes |
| $B$ | môđun nén khối, GPa | @sec:hld-squeeze |
| $V$ | thể tích của một mol, cm³/mol | @sec:hld-from-squeeze |

## Sáu câu hỏi cho ngày mai

Hãy gấp sách lại và trả lời, sau đây một ngày. Câu nào không nhớ ra thì trở lại mục ghi trong ngoặc.

1. Vì sao tổng trên các lớp cầu cứ nhảy, và nó sai ở đâu? (@sec:hld-order)
2. Bao nhiêu phần của lực hút đến từ lớp của chính ion, và điều đó liên quan gì đến sự tách lớp? (@sec:hld-layer-by-layer)
3. Làm sao một máy ép cho bạn biết lực đẩy dốc đến đâu? (@sec:hld-from-squeeze)
4. Hãy kể bốn phần của năng lượng muối kèm theo dấu, và xếp chúng theo độ lớn. (@sec:hld-balance)
5. Điều gì xảy ra ở chỗ cắt khi một nửa tinh thể muối trượt đi một bước? (@sec:hld-one-step-aside)
6. Nhờ ba dấu hiệu nào mà bạn nhận ra hình ảnh những ion không còn dùng được? (@sec:hld-warning-signs)
