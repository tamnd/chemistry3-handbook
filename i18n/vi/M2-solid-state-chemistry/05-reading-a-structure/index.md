---
title: Đọc một cấu trúc
source: content/M2-solid-state-chemistry/05-reading-a-structure/index.md
source_hash: 9c8b3bc9
translator: agent:vi-2026-12
reviewed_by: ""
---

Hai cái đĩa nằm trên bàn. Đĩa nào cũng đựng một thứ bột trắng, và không ai nhìn bằng mắt mà phân biệt được chúng. Có người chiếu một tia X qua mỗi thứ bột và đếm xem ở mỗi góc có bao nhiêu tia đi ra. Cả hai thứ bột chỉ trả lời ở vài góc rất rõ, còn ở mọi góc khác thì im lặng. Dưới 60°, thứ bột thứ nhất có năm vạch như thế. Thứ bột thứ hai có bốn.

Cả hai chất rắn đều dựng từ những khối lập phương, và các vạch cho biết điều đó. Nếu thứ bột thứ hai có cấu trúc như thứ nhất, chỉ khác là khối lập phương to hơn, thì phải có thêm hai vạch ở chỗ những vòng tròn đỏ. Ở đó không có gì. *Các vạch thiếu nói lên điều gì?*

::: figure fig:pdr-opening {fig=m2-05-opening-two-white-powders width=1}
Hai thứ bột trong cùng một tia. Chỗ đứng và độ cao của các vạch được đo năm 1953; hình dạng của mỗi pic là do chúng tôi vẽ [@swanson1953; @swanson1953a]. Độ cao được vẽ theo căn bậc hai của cường độ, để thấy được cả những vạch yếu.
:::

Năm 1913, chính câu đố ấy nằm trên bàn của William Lawrence Bragg, lúc ông mới bắt đầu sự nghiệp. Ông có muối mỏ và potassium chloride (kali clorua), và một trong hai cho một hình đơn giản hơn chất kia. Khi hiểu ra vì sao, ông biết muối được dựng nên như thế nào. Bạn đã gặp câu trả lời theo một hướng của một tinh thể ở @sec:brg-why-is-one-simpler. Bây giờ bạn tính nó cho mọi vạch, và công cụ bạn làm ra để tính sẽ đọc được phần lớn các chất rắn đơn giản.

::: figure fig:pdr-three-views {fig=m2-05-three-views-a-pattern width=1}
Một giản đồ qua ba cách nhìn. Bên trái, những gì bạn thấy trên bàn. Ở giữa, các hạt bột làm gì. Bên phải, kí hiệu nói gì.
:::

Đọc chương này, không ai cần có dụng cụ. Các vạch nằm trong những bảng ai cũng mở được, và bạn đọc chúng bằng bút chì và máy tính bỏ túi. Từ *mạng* chỉ hình mẫu gồm các điểm lặp lại, không bao giờ chỉ chính tinh thể. Các cạnh được ghi bằng picômét, pm. Các bài báo cũ dùng ångström, và 1 Å là 100 pm.

## Mục tiêu

Sau chương này bạn có thể:

- nói vì sao một tinh thể cho các đốm, còn một thứ bột cho các vòng;
- đổi góc ra khoảng cách, và đổi khoảng cách ra cạnh của ô mạng;
- tính xem vạch nào của một chất rắn đơn giản mạnh, vạch nào yếu và vạch nào thiếu;
- nhận ra hai chất rắn trong cùng một thứ bột, và nói một giản đồ không cho biết được điều gì;
- đọc tệp thông tin của một cấu trúc và đặt ba câu hỏi về nó.

## Bạn đã sẵn sàng chưa?

1. Tia 154 pm chiếu vào những mặt phẳng cách nhau 308 pm. Với phản xạ thứ nhất, $\sin\theta$ bằng bao nhiêu?
2. Một khối lập phương có cạnh $a$. Các mặt phẳng (100) cách nhau bao xa, và các mặt phẳng (200) cách nhau bao xa?
3. Bao nhiêu ion $\ce{Na+}$ và bao nhiêu ion $\ce{Cl-}$ thuộc về một ô mạng của muối?
4. Hai sóng dài bằng nhau và cao bằng nhau gặp nhau. Một sóng trễ nửa sóng. Còn lại gì?

Đây là các câu trả lời. Câu 1: $154/(2 \times 308) = 0{,}25$ (@eq:brg-bragg). Câu 2: $a$ và $a/2$; Chương 1 đếm các mặt phẳng này. Câu 3: mỗi loại bốn ion (@ex:brg-count-the-cell). Câu 4: không còn gì (@sec:brg-two-waves-in-step). Câu 4 trở lại ở @sec:pdr-two-arrows, và nó quyết định cả câu đố.

## Dự đoán

Hãy lấy một tinh thể muối. Trong đầu, bạn thay mọi ion bằng cùng một loại nguyên tử, to bằng nhau, và để mỗi nguyên tử ở nguyên chỗ cũ. Trong năm vạch của bột A còn lại bao nhiêu vạch?

Hãy viết ra một con số và một lí do. Câu trả lời đợi bạn ở @sec:pdr-like-a-simple-cube.
