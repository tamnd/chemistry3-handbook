---
title: Caffeine trong một cốc trà
source: content/A3-instrumental-analysis/09-gas-and-liquid-chromatography/08-caffeine-in-a-cup.md
source_hash: 0a5327e6
translator: agent:vi-2026-12
reviewed_by: ""
---

**Chỉ dành cho phòng thí nghiệm của trường phổ thông hoặc trường đại học.** Trang này kể người ta thấy gì khi đo caffeine trong trà bằng một cột sắc kí lỏng. Trang bỏ qua các lượng, các bước làm, các cài đặt và việc chuẩn bị, nên không đủ để làm công việc ấy. Chưa có ai đi tham quan như thế này cho cuốn sách. Hướng dẫn làm việc và kế hoạch an toàn là của phòng thí nghiệm.

::: figure fig:clm-page-tea {fig=a3-09-page-tea width=1}
Đường đi của trà qua máy, từ cái cốc đến con số.
:::

::: lab lab:clm-caffeine-in-tea (Caffeine trong trà, nhìn từ bên cạnh) {kind=supervised data=tea-caffeine}

**Bài này cho thấy gì.** Trà đi vào là một chất lỏng màu nâu, và đi ra là một ngọn đồi ứng với caffeine (@fig:clm-page-tea). Một hàng dung dịch đã biết đã chạy qua chính cột ấy trong cùng ngày, và chúng đổi diện tích của ngọn đồi thành nồng độ.

**Ai làm.** Những người đã được đào tạo để dùng máy này. Khách đứng bên cạnh và không chạm tay vào.

::: safety {ghs=GHS02,GHS06,GHS08}

- **Methanol:** nó có trong chất lỏng mà bơm đẩy đi. Nó độc khi nuốt phải, hít phải hoặc dính vào da, nó gây tổn thương các cơ quan, và nó dễ cháy [@pubchem2026]. Các chai luôn đậy kín, đặt ở chỗ có hút khí và không có ngọn lửa. Ai cầm đến chúng thì mang găng tay, áo choàng và kính bảo hộ.
- **Áp suất cao:** giữa bơm và cột, chất lỏng chịu áp suất vài trăm atmosphere. Một tia mảnh có thể xuyên qua da vào trong cơ thể, và vết thương lúc đầu trông vô hại [@wikipediainjectioninjury2026]. Không ai dùng tay để dò chỗ rò, và không ai mở một mối nối nào khi bơm đang chạy. Bị thương như thế thì phải đến bệnh viện ngay lập tức.
- **Tia tử ngoại:** đèn của đầu dò gây hại cho mắt. Vỏ máy luôn đóng.
- **Trà trong phòng thí nghiệm** là một mẫu. Không ai uống nó, và không cốc nào từ bếp được đem vào phòng này.
- **Vứt bỏ và dọn dẹp:** chất lỏng ra khỏi đầu dò vẫn còn methanol. Nó được gom vào một chai đậy kín có nhãn, và không bao giờ đổ xuống bồn rửa.
- **Khi có gì không ổn:** khách rời khỏi phòng và gọi người phụ trách.

:::

**Người ta thấy gì.** Có thể bạn nghĩ màu nâu của trà sẽ làm nên chuyện gì đó. Không hề. Chất lỏng biến mất vào một cái hộp thép, và trong hơn một phút, màn hình chỉ có một đường nằm ngang. Rồi cả một đám đông đến cùng lúc ở gần $t_0$: mọi thứ mà chất nhồi không muốn giữ. Đường ấy lại hạ xuống. Sau đó là những ngọn đồi nhỏ chẳng ai biết tên. Rồi đến một ngọn cao hơn các ngọn khác và đứng riêng một mình, đúng ở thời gian mà mẫu caffeine đã biết cho thấy sáng nay.

Người ta nhìn sườn của ngọn đồi này lâu hơn nhìn con số của nó. Sườn có trơn không? Có cái vai nào không? Đường ấy có trở về đường nền không? Xong những câu ấy, con số mới có giá trị.

**Câu hỏi cho buổi tham quan.** Hãy viết các câu trả lời ra.

1. Hôm nay làm sao anh chị biết ngọn đồi này là caffeine chứ không phải chất nào khác?
2. Giữa các mẫu, bao lâu anh chị chạy một dung dịch đã biết, và làm gì nếu nó đã dời chỗ?
3. Đầu dò này không nhìn thấy gì trong một cốc trà?
4. Lần gần đây nhất, cột bị tắc vì cái gì?

:::

## Các con số của một ngày {#sec:clm-tea-numbers}

Máy đã làm xong việc của nó, và tờ giấy nằm trên bàn của bạn. Các diện tích dưới đây là một mô hình do chúng tôi đặt ra, tính theo đơn vị của đầu dò.

| Dung dịch đã biết (mg/L) | 25 | 50 | 100 | 150 |
| ------------------------ | ---- | ---- | ---- | ---- |
| diện tích | 12,6 | 24,8 | 50,3 | 74,9 |

Một lần pha trà xanh được bơm ba lần, với các diện tích 42,1; 41,6 và 42,5.

**Đến lượt bạn.** Hãy vẽ đường thẳng, hoặc tính nó. Một lít trà này có bao nhiêu caffeine, và một cốc 200 mL có bao nhiêu?

Đường thẳng khớp nhất là $A = 0{,}4999\,c + 0{,}03$. Trung bình của ba diện tích là 42,07, và từ đó ta được 84,1 mg/L với độ không đảm bảo 0,4 mg/L. Vậy một cốc có 16,8 mg.

Bạn có được viết 16,8 ± 0,1 mg không? Không! Ba diện tích ấy đến từ *một* lần pha. Chúng cho biết máy lặp lại chính nó tốt đến đâu. Trong nghiên cứu ở @ex:clm-tea-in-a-cup, hai lần pha cùng một loại trà phân tán 12,7 phần trăm [@ayakdas2025]. Với một cốc có 16,8 mg, đó là khoảng 2 mg. Câu trả lời trung thực là "khoảng 17 mg, và cốc tiếp theo từ cùng gói trà ấy có thể có 15 hoặc 19".

Con số ấy có nghĩa gì với một người? Đó không phải là câu hỏi cho một cái cột. Hãy hỏi bác sĩ hoặc dược sĩ.
