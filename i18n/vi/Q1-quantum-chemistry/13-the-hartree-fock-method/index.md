---
title: Phương pháp Hartree-Fock
source: content/Q1-quantum-chemistry/13-the-hartree-fock-method/index.md
source_hash: 2466874c
translator: agent:vi-2026-12
reviewed_by: ""
---

::: figure fig:scf-opening {fig=q1-13-opening-sofa width=1}
Hai người khiêng ghế sofa trong một căn phòng tối. Không ai thấy ai. Mỗi người bước một bước, cảm thấy cái ghế đã xê dịch về đâu, rồi bước tiếp.
:::

Hai người khiêng một cái ghế sofa qua căn phòng tối. Người thứ nhất sẽ bước ngay đến đúng chỗ, nếu cô biết người thứ hai đang đứng đâu. Người thứ hai cũng chờ đúng tin ấy về cô. Vậy là không ai bắt đầu được.

Thế mà họ vẫn làm được. Một người bước một bước chắc chắn là sai. Cái ghế đẩy người kia, và người kia cũng bước theo. Sau năm sáu bước thì không còn gì đẩy nữa, và cả hai đứng yên.

Các electron trong một phân tử đặt ra đúng câu đố ấy. Muốn biết electron 1 đi đâu, bạn phải biết electron 2 ở đâu, vì nó đẩy. Muốn biết electron 2 đi đâu, bạn phải biết electron 1 ở đâu. **Vậy máy tính bắt đầu thế nào?**

Nó bước một bước chắc chắn là sai. Toàn bộ ý tưởng của chương này là như vậy, và phần lớn các con số mà nhà hoá học tính cho phân tử đều khởi đầu từ đó. Bạn sẽ không cần máy tính. Bạn lấy một phân tử có hai electron và một tấm thẻ có mười con số, rồi đi năm vòng bằng bút chì. Phân tử ấy là một phân tử nổi tiếng.

::: figure fig:scf-three-views {fig=q1-13-three-views-heh width=1}
Ion helium hiđrua qua ba góc nhìn. Bạn sẽ thấy trên trời một đám khí phát sáng, trong ánh sáng của nó có một vạch ở vùng hồng ngoại xa. Hai electron nằm sát helium và vươn sang phía hydrogen. Còn đối với phép tính, phân tử là một tấm thẻ có vài con số.
:::

Liên kết hoá học đầu tiên của vũ trụ là liên kết giữa một nguyên tử helium (heli) và một proton. Các nhà thiên văn đã tìm ion $\ce{HeH+}$ trên bầu trời suốt mấy chục năm. Năm 2019, một nhóm báo tin đã thấy nó trong lớp vỏ khí phát sáng quanh một ngôi sao già, nhờ một vạch ở 0,149 mm [@gusten2019]. Trong phòng thí nghiệm thì người ta biết ion này từ năm 1925. Nó có hai electron, và không có sự đối xứng nào giúp được bạn. Vì vậy nó là phân tử nhỏ nhất cho thấy phương pháp làm việc ra sao.

## Mục tiêu

Học xong chương này, bạn có thể:

- nói được "tự hợp" nghĩa là gì, và khi nào thì dừng một phép tính cứ đi vòng tròn;
- viết năng lượng của một nguyên tử thành tổng của ba loại số hạng;
- tính độ xen phủ, giá của chuyển động, lực hút và lực đẩy cho hai đường cong hình chuông;
- làm đủ mọi vòng cho $\ce{HeH+}$ và cho $\ce{H2}$ bằng bút chì;
- đọc một mức như cái giá của một electron, và nói được khi nào cách đọc ấy không còn đúng;
- đọc từng dòng một chương trình ngắn tính cho phân tử.

## Bạn đã sẵn sàng chưa?

1. Hai electron cùng spin nằm trong hai orbital. Năng lượng có số hạng nào mà hai electron khác spin không có?
2. Bạn trộn hai hàm số xen phủ nhau. Phương trình nào cho cách trộn tốt nhất?
3. Trong helium, mỗi electron chuyển động trong đám mây của electron kia. Điều này làm lực hút mà nó chịu thay đổi thế nào?
4. Cả hai electron của $\ce{H2}$ ở trong một orbital, là tổng của hai hàm số. Năng lượng được ghép lại từ những phần nào?

Đáp án như sau. Câu 1: đó là số hạng trao đổi $-K_{ab}$, sinh ra từ sự đổi dấu khi hai electron đổi chỗ cho nhau (Chương 6 của tập này). Câu 2: phương trình là $\mathsf{HC} = \mathsf{SCE}$, với bảng năng lượng ở bên trái và bảng xen phủ ở bên phải (Chương 7). Câu 3: lực hút yếu đi, và hàm đơn tốt nhất cư xử như thể điện tích là 1,69 chứ không phải 2 (Chương 8). Câu 4: với $\ce{H2}$, bạn cộng hai lần năng lượng của một electron khi chỉ có một mình nó, rồi lực đẩy giữa hai electron, rồi lực đẩy giữa hai hạt nhân (Chương 11). Nếu đáp án câu 2 còn mới với bạn, hãy đọc Chương 7 trước. Phần toán mở đầu ngắn gọn thì có ở @sec:eig-levels.

## Dự đoán

Bạn bắt đầu phép tính cho $\ce{HeH+}$ bằng một phỏng đoán vô lí: cả hai electron ở chỗ hydrogen, không có electron nào ở helium. Rồi bạn đi hết vòng này đến vòng khác. Kết thúc sẽ ra sao?

- A: ra những con số khác với khi đoán tốt, vì đã khởi đầu sai.
- B: ra đúng những con số như khi đoán tốt.
- C: không có kết thúc, vì các con số chạy đi mất.

Hãy viết ra chữ cái bạn chọn và một lí do. @sec:scf-another-start có câu trả lời, và có cả một điều bất ngờ về số vòng.
