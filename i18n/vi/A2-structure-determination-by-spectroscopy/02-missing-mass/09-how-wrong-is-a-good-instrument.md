---
title: Một thiết bị tốt sai đến mức nào?
source: content/A2-structure-determination-by-spectroscopy/02-missing-mass/09-how-wrong-is-a-good-instrument.md
source_hash: ff54d010
translator: agent:vi-2026-12
reviewed_by: ""
---

## Mười một pic đã biết tên {#sec:mas-empa-peaks}

Bạn cần một cái máy tính bỏ túi, và không phải chạm vào chất nào. Các pic lấy từ hai bản ghi trong bộ sưu tập của Empa: ethanal và propane, cả hai khí đều tinh khiết và được đo trên cùng một kiểu thiết bị [@empaei2025]. Với mười một pic trong đó, không ai phải nghi ngờ công thức, vì phân tử có ít nguyên tử và không có gì khác hợp. Vì thế chúng kiểm tra được thiết bị.

::: lab lab:mas-empa-gases (Một thiết bị tốt sai đến mức nào?) {kind=data data=empa-ei}

| Bản ghi | Ion | Tính, u | Đo, u |
| --- | --- | --- | --- |
| ethanal | $\ce{C2H2^+}$ | 26,01510 | 26,01599 |
| ethanal | $\ce{CHO^+}$ | 29,00219 | 29,00321 |
| ethanal | $\ce{C2H2O^+}$ | 42,01002 | 42,01073 |
| ethanal | $\ce{C2H3O^+}$ | 43,01784 | 43,01845 |
| ethanal | $\ce{C2H4O^+}$ | 44,02567 | 44,02619 |
| propane | $\ce{C2H3^+}$ | 27,02293 | 27,02240 |
| propane | $\ce{C2H5^+}$ | 29,03858 | 29,03818 |
| propane | $\ce{C3H3^+}$ | 39,02293 | 39,02236 |
| propane | $\ce{C3H5^+}$ | 41,03858 | 41,03797 |
| propane | $\ce{C3H7^+}$ | 43,05423 | 43,05362 |
| propane | $\ce{C3H8^+}$ | 44,06205 | 44,06131 |

1. *Tính.* Chọn một ion trong danh sách và tự cộng khối lượng của nó, với bảng đồng vị trong @sec:mas-not-a-count và bớt đi một electron. Bạn có ra cột thứ ba không?
2. *Tính.* Dùng @eq:mas-ppm cho năm pic của ethanal, rồi cho bao nhiêu pic của propane tuỳ bạn. Giữ nguyên dấu.
3. *Vẽ.* Vẽ $\Delta$ theo khối lượng, với một kí hiệu cho ethanal và một kí hiệu khác cho propane.
4. *Nhìn.* Các điểm có tản mát như những mũi phi tiêu quanh tâm bia không? Hay hình vẽ có một quy luật?
5. *Quyết định.* Bạn có một pic mới của thiết bị này, gần 28 u, từ bản ghi của ethanal. Bạn mở lưới rộng bao nhiêu? Hãy ghi con số ra trước khi đọc tiếp.
6. *Dùng nó.* Bản ghi của ethanal có một pic ở 28,00645, cao 4 phần trăm. Các ứng viên là $\ce{CO^+}$ (27,99437), $\ce{N2^+}$ (28,00560), $\ce{CH2N^+}$ (28,01818) và $\ce{C2H4^+}$ (28,03075). Ai còn trong danh sách?

:::

## So sánh {#sec:mas-empa-compare}

**Các sai số.** Với ethanal bạn được +34, +35, +17, +14 và +12 ppm. Với propane là −20, −14, −15, −15, −14 và −17 ppm.

::: figure fig:mas-empa-errors {fig=a2-02-lab-empa-errors width=1}
Sai số của mười một pic đã biết công thức. Mỗi vòng tròn là một pic của ethanal, mỗi hình vuông là một pic của propane. Số liệu đo: Empa, các bản ghi ACETALDEHYDE và PROPANE của MassBank, CC BY; các sai số do chúng tôi tính.
:::

**Đây không phải là tản mát.** Mọi sai số của ethanal đều dương, và mọi sai số của propane đều âm. Nếu chỉ là ngẫu nhiên, như tung một đồng xu mười một lần, thì chuyện này gần như không xảy ra. Ở ethanal, sai số còn tăng về phía khối lượng nhỏ. Hai khí được đo trong hai lần chạy khác nhau, và ở mỗi lần, thang khối lượng lệch đi một chút theo kiểu riêng. Vì thế các pic của một bản ghi *cùng nhau* sai. F3 gọi đó là sai số hệ thống, và đó là tin tốt: đã cùng sai thì cùng sửa được.

**Tấm lưới.** Tờ giới thiệu của một thiết bị cho một con số. Bạn có con số tốt hơn. Trong bản ghi của ethanal, gần 28 u, các pic cao hơn giá trị đúng khoảng 32 đến 35 ppm. Người cẩn thận lấy tấm lưới 40 ppm về mỗi phía, và nó phủ hết mọi điều bạn đã thấy. Người khéo thì dời tấm lưới trước: trừ 33 ppm khỏi khối lượng đo được, và khi đó 10 ppm về mỗi phía là đủ. Cả hai đều đúng, nếu họ ghi lại mình đã làm gì.

**Pic ở 28.** Sai số của bốn ứng viên là:

| Ion | $\Delta$, ppm | Có trong lưới 40 ppm? |
| --- | --- | --- |
| $\ce{CO^+}$ | +432 | không |
| $\ce{N2^+}$ | +30 | có |
| $\ce{CH2N^+}$ | −419 | không |
| $\ce{C2H4^+}$ | −867 | không |

Bạn còn nhớ ý hay trong @sec:mas-ethanal: ethanal mất $\ce{CH4}$ và để lại $\ce{CO^+}$ nặng 28 u. Manh mối này loại nó. Chỉ còn lại nitơ, và +30 ppm đúng là sai số của bản ghi này ở gần 28 u. Nhưng ethanal không có nguyên tử nitơ nào! Vậy pic này hoàn toàn không phải do ethanal mà có.

**Nitơ từ đâu đến?** Ta nghĩ ngay đến không khí, và @lab:mas-instrument đã cho biết vì sao. Nhưng hãy thử ý nghĩ ấy trước khi ưng nó. Trong không khí, cứ bốn phân tử nitơ thì có một phân tử oxygen, nên ở 31,99 phải có một pic cao khoảng 1 phần trăm. Danh sách ghi những pic nhỏ đến một phần mười phần trăm, mà ở 32 thì không có gì. Vậy không khí thường không hợp lắm. Có phải oxygen đã phản ứng trên một bộ phận nóng, hay những người lập danh sách đã bỏ nó ra, hay nitơ đã đi cùng khí từ trong bình? Bản ghi không nói, và chúng tôi chưa hỏi. Ở chỗ này hồ sơ vẫn để ngỏ.

**Còn gì chưa rõ.** Danh sách của ethanal có những pic nhỏ ở 28,96; 42,96 và 41,95, ngay bên trái những pic mạnh, và không công thức nào của C, H, N và O hợp với chúng. Chúng tôi không biết chúng là gì. Có thể đó là cái bóng mà một pic mạnh để lại trong đầu dò. Phổ thật nào cũng có vài vạch mà chưa ai giải thích được. Một báo cáo trung thực thì nêu chúng ra.

## Thay đổi một điều {#sec:mas-empa-change}

Hãy hiệu chỉnh bản ghi của propane. Các sai số của nó nằm gần −16 ppm, nên hãy cộng 16 ppm vào mỗi khối lượng đo được và tính lại các sai số. Bây giờ bạn lấy tấm lưới rộng bao nhiêu? Rồi hãy hỏi một câu khó chịu. Bạn đã dùng cùng những pic ấy vừa để tìm mức hiệu chỉnh vừa để thử nó. Bạn có thể để riêng pic nào ra khỏi bước đầu, để có một nhân chứng trung thực cho bước sau?
