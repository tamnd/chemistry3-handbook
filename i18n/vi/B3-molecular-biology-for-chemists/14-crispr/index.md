---
title: CRISPR
source: content/B3-molecular-biology-for-chemists/14-crispr/index.md
source_hash: 752a290c
translator: agent:vi-2026-12
reviewed_by: ""
---

Năm 1987, một nhóm ở Nhật Bản đọc một gen của vi khuẩn, từng chữ một. Phía sau gen ấy, họ thấy một thứ mà họ không hề đi tìm. Cùng một đoạn văn bản đứng ở đó năm lần, và giữa hai bản liền nhau có 32 chữ khác. Họ đưa nó vào bài báo, và không ai nói được nó dùng để làm gì. *Nếu là bạn, bạn sẽ hỏi gì tiếp theo?*

::: figure fig:cpr-opening {fig=b3-14-opening-five-times-the-same width=1}
Năm đoạn giống nhau trong một dòng văn bản, và giữa hai đoạn liền nhau là một thứ khác. Dòng ấy được ngắt thành ba hàng. Mọi chữ đều tự đặt ra cho trang này.
:::

Phải mười tám năm sau mới có người biết các chữ nằm *giữa* những bản ấy là gì. Chúng là những đoạn từ DNA của virus. Con vi khuẩn mang theo một danh sách những kẻ thù cũ, và nó mang theo một protein biết so sánh. Trong chương này, bạn đi theo danh sách ấy từ câu văn bối rối đầu tiên cho đến một protein cắt DNA ở một chỗ mà bạn có thể viết ra.

Nhiều người đã nghe cái tên CRISPR, và phần lớn đã nghe kèm theo nó cùng một câu: "Nó viết lại gen." Hãy nhìn hình ở giữa của @fig:cpr-three-views và thử tìm cây bút. Không có cây bút nào. *Protein ấy biết cắt, và nó chỉ làm được có thế.* Vậy thì ai viết?

::: figure fig:cpr-three-views {fig=b3-14-three-views-cas9 width=1}
Một vết cắt ở một chỗ trong ba cách nhìn. Với con mắt, một dải trong khối gel thành hai. Ở mức phân tử, một protein áp một RNA dẫn đường vào một mạch và cắt cả hai mạch. Trên giấy có một con số: RNA dẫn đường ấy khớp do ngẫu nhiên ở bao nhiêu chỗ?
:::

Chương này kể protein tìm ra chỗ của mình như thế nào, nó chắc đến mức nào, và điều gì đến sau vết cắt. Ở đây không có quy tắc nào để chọn một RNA dẫn đường và không có danh sách đích nào. Chương này không nói làm sao đưa một protein như thế vào tế bào. Phần cuối đặt ra những câu hỏi mà hoá học không trả lời được, và nó đưa cho bạn câu trả lời của những người khác kèm tên của họ, không phải của chúng tôi.

## Mục tiêu

Học xong chương này, bạn có thể:

- kể lại khám phá này như một chuỗi quan sát, và nói quan sát nào làm cho ý "trí nhớ" trở nên khó chối bỏ;
- nói protein tìm cái gì trước tiên, và cái gì mở chuỗi xoắn ra;
- tính xem có bao nhiêu chỗ khớp do ngẫu nhiên, khi không chữ nào sai, khi một chữ sai và khi hai chữ sai;
- nói mỗi cách vá để lại điều gì, và dự đoán khung đọc;
- phân biệt một câu hỏi về sự kiện với một câu hỏi về giá trị.

## Bạn đã sẵn sàng chưa?

1. Một mạch đọc là 5′-CGAGT-3′. Mạch kia đọc là gì, khi đọc từ đầu 5′ của chính nó?
2. Một chữ trong một mạch bị hỏng. Làm sao tế bào biết chữ nào phải đứng ở đó?
3. Có bao nhiêu văn bản khác nhau dài 20 chữ?
4. Một lời nhắn mất một chữ ở gần chỗ bắt đầu. Điều gì xảy ra với các từ phía sau?

Câu trả lời như sau. Ở câu 1, nó đọc là 5′-ACTCG-3′, vì hai mạch chạy ngược chiều nhau (@sec:dna-opposite). Ở câu 2, mạch kia nói cho biết (@sec:dmg-cut-fill-close). Hãy nhớ câu trả lời này, vì trong chương này *cả hai* mạch đều bị cắt. Ở câu 3, có $4^{20} = 1{,}1\times10^{12}$ văn bản. Ở câu 4, tất cả chúng bị đọc trong một khung sai (@sec:cdn-one-two-three).

## Dự đoán

Một gen bị cắt qua cả hai mạch. Tế bào vá vết cắt, và trong lúc đó một số chữ bị mất đi hoặc được thêm vào, khi thì chừng này, khi thì chừng kia. Trong bao nhiêu phần trăm số trường hợp thì khung của văn bản vẫn đúng: khoảng 10, 33, 50 hay 90 phần trăm?

Hãy viết ra điều bạn đoán và một lí do. Câu trả lời nằm ở @sec:cpr-frame, và nó đến qua hai bước. Bước thứ nhất là một phép tính mà bạn làm được ngay bây giờ. Bước thứ hai là một phép đo sửa lại phép tính ấy.
