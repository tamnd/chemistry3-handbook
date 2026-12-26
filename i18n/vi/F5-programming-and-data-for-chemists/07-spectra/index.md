---
title: Phổ
source: content/F5-programming-and-data-for-chemists/07-spectra/index.md
source_hash: dd16f8d3
translator: agent:vi-2026-12
reviewed_by: ""
---

::: figure fig:fou-opening {fig=f5-07-opening-wavy-line width=1}
Bản ghi của một đầu dò (trên) và phổ mà một chương trình làm ra từ đó (dưới). Cả hai do máy tính tính ra cho chương này: một cái đèn sáng ở mọi màu hồng ngoại, và carbon dioxide đứng chắn ánh sáng. Chỗ của hai khoảng trống là số đo thật [@nistco2vib2026], còn bề rộng của chúng là bịa ra.
:::

Hãy nghĩ đến một máy đo phổ hồng ngoại, và mở nắp nó ra, chỉ trong đầu thôi. Bạn tìm bộ phận tách ánh sáng ra: một lăng kính, hay một tấm có khía rãnh mịn. Không có. Bạn thấy một cái đèn, vài tấm gương và một đầu dò. Một trong các tấm gương trượt vài milimét, qua rồi lại, và cả máy chỉ có thế là chuyển động.

Đầu dò viết ra một đường gợn sóng. Ở giữa có một cú vọt cao, và về hai phía, các gợn sóng chạy xa dần và nhỏ dần. Đó là đường bên trên của @fig:fou-opening. Đường bên dưới có hai khoảng trống, ở 667 và ở 2349 sóng trên một xentimét, và nhà hoá học đọc ra ngay: carbon dioxide. Cả hai đường đến từ cùng 1024 con số. Đầu dò chưa bao giờ thấy đường bên dưới.

Vậy phổ đã ở đâu? Nó ở trong các gợn sóng, và một chương trình đã lấy nó ra. Dọc đường, chương trình ấy phải chọn: bản ghi dài bao nhiêu, đọc dày đến đâu, xử lí hai đầu thế nào, và làm gì với nhiễu. Người ngồi trước màn hình ít khi được nghe về những chuyện ấy. Sau chương này, bạn tự chọn được từng điều, và biết mỗi lựa chọn phải trả giá gì.

::: figure fig:fou-three-views {fig=f5-07-three-views-infrared width=1}
Một phép đo nhìn theo ba cách. Thiết bị đóng kín. Các phân tử carbon dioxide uốn và kéo giãn, và trong lúc ấy lấy bớt ánh sáng của chùm sáng; các con số là số sóng trong một xentimét. Bản ghi, tất cả những gì chương trình nhận được.
:::

Ta bắt đầu với tám con số và một cây bút chì. Rồi đến tấm gương, độ dài và bước của một bản ghi, một kết thúc êm, và sau cùng là nhiễu. Các chương trình đều ngắn, cái dài nhất cỡ một tấm bưu thiếp. Như mọi khi trong tập này, kết quả in ra nào cũng có trên trang giấy, nên bạn theo được hết mà không cần máy tính.

## Mục tiêu

Sau chương này bạn có thể:

- làm một phép biến đổi với tám con số bằng tay, và nói trong đó có những sóng nào;
- nói độ dài của một bản ghi quyết định điều gì, và bước giữa hai số đo quyết định điều gì;
- chọn một cửa sổ, và nêu cái giá của nó;
- nói trung bình của nhiều lượt quét và trung bình của các số đo bên cạnh làm gì với một pic và với nhiễu của nó.

## Bạn đã sẵn sàng chưa?

1. Một mũi tên có độ dài 1 quay trọn ba vòng trong lúc bạn đọc tám lần, cách đều nhau. Từ số đo này đến số đo sau, nó quay mấy phần của một vòng?
2. Một mũi tên quay một vòng, và bạn nhìn ngọn của nó vào nhiều thời điểm rải đều trên vòng ấy. Trung bình của mọi vị trí là bao nhiêu?
3. Hai nốt khác nhau 2 vòng trong một giây. Bạn phải nghe khoảng bao lâu mới biết được chúng là hai?
4. Một pic có độ cao $h$ và có hình cái chuông của Gauss. Độ rộng của nó ở nửa độ cao là bao nhiêu, nếu $\sigma$ bằng 4 điểm?

Đây là đáp án. Ở câu 1, nó quay $\tfrac{3}{8}$ vòng, tức 135° (@sec:wav-turns-add). Ở câu 2, trung bình bằng 0, vì mỗi vị trí có một vị trí khác nằm đúng phía đối diện (@sec:wav-mean). Ở câu 3 là khoảng nửa giây, một phần hai (@sec:wav-length). Ở câu 4 là $2{,}355 \times 4 = 9{,}4$ điểm. Các con số của cái chuông có ở Chương 6.

## Dự đoán

Một sóng quay 90 vòng trong một giây. Trong giây ấy bạn đọc nó 100 lần, cách đều nhau, rồi vẽ một đường trơn qua 100 điểm của mình. Đường trên giấy của bạn quay bao nhiêu vòng trong một giây? Hãy viết ra một con số rồi mới đọc tiếp. Đáp án ở @sec:fou-looks-slow.
