---
title: Những con số lên xuống
source: content/P6-statistical-thermodynamics/12-ups-and-downs/index.md
source_hash: 7312b3bf
translator: agent:vi-2026-12
reviewed_by: ""
---

Một sợi RNA căng giữa hai hạt cườm thuỷ tinh. Mỗi hạt cườm nhỏ hơn một hạt bụi. Sợi ấy đã gập lại trên chính mình, như một cái khoá kéo. Một cái máy dịch một hạt cườm, và khoá kéo mở ra. Máy ghi lại công: 114 đơn vị $kT$. Rồi người ta cho sợi đóng lại, và mở nó ra lần nữa đúng như trước. Lần này tốn 117. Rồi 111.

Không có gì thay đổi cả. Vẫn sợi ấy, vẫn nước ấy, và hạt cườm vẫn đi đúng con đường ấy. Trong một phòng thí nghiệm tốt, đến đây người ta sẽ đi tìm lỗi.

::: figure fig:ups-opening {fig=p6-12-opening-thread-between-beads width=1}
Một sợi RNA gập lại giữa hai hạt cườm, vẽ theo lời mô tả của các tác giả [@liphardt2002; @collin2005]. Kích thước không theo đúng tỉ lệ. Ba giá trị của công là ví dụ do chúng tôi đặt ra, gần với trung bình đo được là 113,8 $kT$.
:::

Chuyện còn rắc rối hơn. Định luật thứ hai nói rằng việc mở sợi tốn *ít nhất* bao nhiêu công. Với sợi này, con số ấy là 110,3 $kT$. Thế mà có những lần kéo tốn ít hơn, 109 hoặc 107. Có ai đã phá định luật thứ hai bằng hai hạt cườm thuỷ tinh chăng?

Không có ai cả. Nhưng bạn sẽ cần đọc định luật ấy kĩ hơn, và chương này giúp bạn làm điều đó. Dọc đường, bạn sẽ thấy rằng khi một con số cứ lên xuống thì đó không phải là vết bẩn trên con số. Đó là một con số thứ hai, và bạn được nó mà không mất gì.

::: figure fig:ups-three-views {fig=p6-12-three-views-wobble width=1}
Ba cách nhìn sự thăng giáng. Trái: một giọt nước trên kính hiển vi. Giữa: những hạt đi vào một cửa sổ nhỏ rồi rời khỏi nó. Phải: mỗi số đếm được nhìn thấy bao nhiêu lần.
:::

## Mục tiêu

Sau chương này, bạn có thể:

- từ trung bình của một phép đếm, nói nó phải lên xuống bao nhiêu, và khi nó lên xuống ít hơn hoặc nhiều hơn thì điều đó nghĩa là gì;
- tìm ra nhiệt dung từ sự lên xuống của năng lượng;
- nói một chuỗi có $N$ mắt xích dài bao nhiêu, và nó kéo mạnh đến đâu dù bên trong không có lò xo nào;
- tính năng lượng tự do từ những giá trị của công mà không giá trị nào giống giá trị nào;
- nói định luật thứ hai cấm điều gì với một phân tử, và không cấm điều gì.

## Bạn đã sẵn sàng chưa?

1. Bạn tung 400 đồng xu cân đối. Bạn dự đoán bao nhiêu mặt ngửa, và con số ấy lệch đến đâu?
2. Một phân tử có hai trạng thái, cách nhau 1 $kT$. Tỉ lệ ở trạng thái trên là bao nhiêu?
3. Từ cái tổng $q$, làm sao tìm ra năng lượng Helmholtz?
4. Một biến đổi ở nhiệt độ không đổi có $\Delta A = +5$ kJ. Cần ít nhất bao nhiêu công để nó xảy ra?

Các câu trả lời là: 200, thêm bớt 10 (@law:thr-width). 0,269 (@law:bol-ratio). $A = -kT\ln q$ cho một phân tử (@law:prt-helmholtz). 5 kJ (@eq:gib-most-work-a, với các dấu đổi ngược lại).

## Dự đoán

Hãy nghĩ đến một khối lập phương nhỏ trong một cốc nước ở 25 °C, mỗi cạnh 10 nm. Nó không có vách nào cả. Năng lượng ra vào qua sáu mặt của nó. Nhiệt độ của nó lên xuống bao nhiêu: một phần triệu độ, nửa độ, hay năm độ? Hãy viết ra điều bạn đoán. Câu trả lời ở @sec:ups-cube.
