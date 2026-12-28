---
title: Điện cực và cảm biến
source: content/A3-instrumental-analysis/11-electrodes-and-sensors/index.md
source_hash: d93c3e20
translator: agent:vi-2026-12
reviewed_by: ""
---

::: figure fig:sen-opening-glass-in-lemonade {fig=a3-11-opening-glass-in-lemonade width=1}
Một cái bầu thuỷ tinh mỏng trong cốc nước chanh. Thành của nó không cho nước chanh vào, vậy mà màn hình nhỏ vẫn chỉ 3,10.
:::

Một cái bầu thuỷ tinh được nhúng vào cốc nước chanh. Thuỷ tinh kín. Không giọt nào vào được, và chất lỏng bên trong cũng không ra ngoài. Trên một màn hình nhỏ, một con số chạy xuống, chậm dần rồi đứng lại ở 3,10. Đó là pH của nước chanh.

Làm sao một bức tường có thể cho bạn biết phía bên kia của nó có gì?

Rồi có người nhấc cái bầu lên, tráng nó và nhúng vào một cốc nước máy. Con số lại chạy. Đọc nó sau năm giây thì bạn đọc một hỗn hợp của hai cốc. Mẫu trước vẫn còn đó, như ở mọi máy đo trong tập này.

Bạn đã gặp cái bầu này ba lần. Trong P2, nó là máy đo độ acid (@sec:ele-ph-meter). Trong A1, bạn lập thang đo bằng hai dung dịch đệm và biết rằng một milivôn là bốn phần trăm (@sec:elc-two-points và @sec:elc-one-millivolt). Trong P7, bạn thấy lớp da của thuỷ tinh (@sec:wal-bulb). Ở những chỗ ấy, cái bầu là một dụng cụ hoặc một câu đố. Ở đây nó là một *máy đo*, và ta mở cái hộp bên cạnh nó. Vì sao máy đo pH cần một lối vào đặc biệt? Nó chỉ gì khi trong cốc có một ion cạnh tranh? Và vì sao có cảm biến hỏi điện áp, còn cảm biến khác lại hỏi dòng điện?

::: figure fig:sen-three-views-electrode {fig=a3-11-three-views-electrode width=1}
Ba cách nhìn một số đọc. Trên bàn, một cái que đứng trong cốc, và một cái hộp chỉ một con số. Ở lớp thuỷ tinh, một bên có ít ion và bên kia có nhiều. Trên giấy, một điểm nằm trên một đường thẳng.
:::

## Mục tiêu

Sau chương này, bạn có thể:

- nói một cái màng so sánh những gì, và vì sao cần hai điện cực;
- lập thang đo bằng hai dung dịch đệm, và nói có thể tin nó đến đâu ở giữa và ở ngoài hai điểm ấy;
- đổi điện áp thành pH kèm sai số, và đổi sai số của điện áp thành sai số của lượng chất;
- tính xem một cái máy kém chỉ bao nhiêu, và nói vì sao một cái máy tốt hầu như không lấy dòng điện;
- hiệu chỉnh cho một ion khác, và nói khi nào điện cực nói dối;
- phân biệt cảm biến đo điện áp với cảm biến đo dòng điện, và chọn một loại kèm lí do.

## Bạn đã sẵn sàng chưa?

1. Một dung dịch có pH 4. Số ion hydrogen của nó gấp bao nhiêu lần dung dịch có pH 7?
2. Một cái pin 1,5 V cho dòng điện chạy qua hai điện trở mắc nối tiếp, 100 Ω và 200 Ω. Điện áp trên điện trở thứ hai là bao nhiêu?
3. Trong phương trình Nernst có hệ số 59,16 mV ở 25 °C. Nó ứng với điều gì?
4. Nước ở 20 °C để lâu trong không khí. Trong một lít có bao nhiêu oxygen?

Đây là các câu trả lời. Câu 1: một nghìn lần (@def:pro-ph). Câu 2: 1,0 V, vì điện áp chia theo tỉ số của các điện trở. Câu 3: ứng với một thay đổi mười lần về hoạt độ của một ion mang một điện tích (@law:ele-nernst). Câu 4: 9,1 mg (@sec:bod-two-litres).

> **Các từ của chương này.** *Màng* là một bức tường mỏng mà một loại ion chạm được vào hoặc đi vào được. *Điện cực* là cái que có màng ở đầu. *Điện cực so sánh* là điện cực thứ hai, luôn giữ nguyên. Trong các công thức, $a$ là hoạt độ. Trong dung dịch loãng, nó gần bằng nồng độ tính theo mol/L (@sec:elc-activity cho biết khi nào thì không bằng).

> **Hai loại con số.** Các độ dốc và các sai số được *tính* bằng những định luật bạn đã biết. Các số đọc từ cốc nước, máy đo và con sông là do chúng tôi đặt ra, và bên cạnh có ghi từ "mô hình". Điện trở của thuỷ tinh và các con số cho những ion cạnh tranh đến từ các nguồn có ghi tên.

## Dự đoán

Một điện cực natri (sodium) đứng trong bát canh. Máy sai một milivôn, và không ai biết điều đó. Lượng natri sai bao nhiêu?

- 0,1 phần trăm
- 1 phần trăm
- 4 phần trăm

Bây giờ một cảm biến loại khác cho một dòng điện, và dòng điện ấy sai một phần trăm. Lượng chất sai bao nhiêu? Hãy chọn hai lần. Các câu trả lời có ở @sec:sen-back và @sec:sen-volts-or-amperes.
