# -*- coding: utf-8 -*-
"""
学生成绩数据分析与可视化项目
==============================
项目主题：学生考试成绩综合分析与可视化
适用场景：班级/年级考试成绩分析、学情分析、教师教学辅助工具
"""

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from matplotlib.font_manager import FontProperties
import warnings
warnings.filterwarnings('ignore')

plt.rcParams['font.sans-serif'] = ['SimHei', 'Microsoft YaHei', 'KaiTi']
plt.rcParams['axes.unicode_minus'] = False

np.random.seed(42)

# ============================================================
# 模块一：数据生成
# ============================================================

def generate_student_data():
    """
    生成模拟学生成绩数据
    包含2个班级，每个班级40-50人
    """
    subjects = ['语文', '数学', '英语', '物理', '化学', '生物']
    
    last_names = ['张', '王', '李', '刘', '陈', '杨', '赵', '黄', '周', '吴',
                  '徐', '孙', '胡', '朱', '高', '林', '何', '郭', '马', '罗']
    first_names = ['伟', '芳', '娜', '秀英', '敏', '静', '丽', '强', '磊', '军',
                   '洋', '勇', '艳', '杰', '娟', '涛', '明', '超', '秀兰', '霞',
                   '平', '刚', '桂英', '华', '建华', '建国', '建军', '建平', '建新', '建民']
    
    data = []
    student_id = 2024001
    
    for class_name in ['一班', '二班']:
        num_students = np.random.randint(40, 51)
        
        for i in range(num_students):
            name = np.random.choice(last_names) + np.random.choice(first_names)
            gender = np.random.choice(['男', '女'])
            
            scores = {}
            for subject in subjects:
                if subject == '语文':
                    score = np.random.normal(78, 12)
                elif subject == '数学':
                    score = np.random.normal(72, 18)
                elif subject == '英语':
                    score = np.random.normal(75, 14)
                elif subject == '物理':
                    score = np.random.normal(68, 16)
                elif subject == '化学':
                    score = np.random.normal(70, 15)
                else:
                    score = np.random.normal(72, 13)
                
                score = max(20, min(100, int(score)))
                scores[subject] = score
            
            total_score = sum(scores.values())
            avg_score = round(total_score / len(subjects), 2)
            
            data.append({
                '学号': student_id,
                '姓名': name,
                '班级': class_name,
                '性别': gender,
                **scores,
                '总分': total_score,
                '平均分': avg_score
            })
            student_id += 1
    
    df = pd.DataFrame(data)
    return df

# ============================================================
# 模块二：数据查看
# ============================================================

def display_data_overview(df):
    """显示数据概况"""
    print("=" * 60)
    print("【数据概况】")
    print("=" * 60)
    print(f"\n数据形状：{df.shape[0]} 行 × {df.shape[1]} 列")
    print(f"\n字段列表：{list(df.columns)}")
    print("\n数据类型：")
    print(df.dtypes)
    print("\n前10行数据预览：")
    print(df.head(10).to_string())
    print("\n数据统计描述：")
    print(df.describe().round(2).to_string())
    print("\n各班级人数统计：")
    print(df['班级'].value_counts())
    print("\n性别分布：")
    print(df['性别'].value_counts())

# ============================================================
# 模块三：数据清洗
# ============================================================

def clean_data(df):
    """数据清洗"""
    print("\n" + "=" * 60)
    print("【数据清洗】")
    print("=" * 60)
    
    print(f"\n缺失值检查：")
    missing = df.isnull().sum()
    print(missing[missing > 0] if missing.sum() > 0 else "无缺失值")
    
    print(f"\n重复值检查：")
    duplicates = df.duplicated().sum()
    print(f"重复记录数：{duplicates}")
    
    subjects = ['语文', '数学', '英语', '物理', '化学', '生物']
    print("\n成绩范围检查（应在0-100之间）：")
    for subject in subjects:
        invalid = df[(df[subject] < 0) | (df[subject] > 100)]
        if len(invalid) > 0:
            print(f"{subject}：发现{len(invalid)}条异常数据")
        else:
            print(f"{subject}：数据正常")
    
    print("\n数据清洗完成！")
    return df

# ============================================================
# 模块四：指标计算
# ============================================================

def calculate_statistics(df):
    """计算各项统计指标"""
    print("\n" + "=" * 60)
    print("【整体成绩概况】")
    print("=" * 60)
    
    subjects = ['语文', '数学', '英语', '物理', '化学', '生物']
    
    stats_data = []
    for subject in subjects:
        scores = df[subject]
        avg = scores.mean()
        max_score = scores.max()
        min_score = scores.min()
        std = scores.std()
        pass_rate = (scores >= 60).sum() / len(scores) * 100
        excellent_rate = (scores >= 85).sum() / len(scores) * 100
        
        stats_data.append({
            '科目': subject,
            '平均分': round(avg, 2),
            '最高分': max_score,
            '最低分': min_score,
            '标准差': round(std, 2),
            '及格率(%)': round(pass_rate, 2),
            '优秀率(%)': round(excellent_rate, 2)
        })
    
    stats_df = pd.DataFrame(stats_data)
    print("\n各科成绩统计：")
    print(stats_df.to_string(index=False))
    
    print(f"\n总分统计：")
    print(f"  平均总分：{df['总分'].mean():.2f}")
    print(f"  最高总分：{df['总分'].max()}")
    print(f"  最低总分：{df['总分'].min()}")
    print(f"  总分标准差：{df['总分'].std():.2f}")
    
    return stats_df

def analyze_score_distribution(df):
    """分析总分分数段分布"""
    print("\n" + "=" * 60)
    print("【总分分数段分布】")
    print("=" * 60)
    
    total_full = 600
    bins = [0, total_full * 0.6, total_full * 0.7, total_full * 0.85, total_full + 1]
    labels = ['不及格(<360)', '及格(360-420)', '良好(420-510)', '优秀(>=510)']
    
    df['分数段'] = pd.cut(df['总分'], bins=bins, labels=labels, right=False)
    distribution = df['分数段'].value_counts().sort_index()
    
    print("\n分数段人数分布：")
    for level, count in distribution.items():
        percentage = count / len(df) * 100
        print(f"  {level}：{count}人 ({percentage:.1f}%)")
    
    return distribution

def analyze_class_comparison(df):
    """班级成绩对比分析"""
    print("\n" + "=" * 60)
    print("【班级成绩对比】")
    print("=" * 60)
    
    subjects = ['语文', '数学', '英语', '物理', '化学', '生物']
    
    class_stats = df.groupby('班级').agg({
        '总分': ['mean', 'max', 'min', 'std'],
        '平均分': 'mean',
        **{subj: 'mean' for subj in subjects}
    }).round(2)
    
    print("\n各班级总分统计：")
    for class_name in df['班级'].unique():
        class_data = df[df['班级'] == class_name]
        print(f"\n  {class_name}：")
        print(f"    平均总分：{class_data['总分'].mean():.2f}")
        print(f"    最高总分：{class_data['总分'].max()}")
        print(f"    最低总分：{class_data['总分'].min()}")
        print(f"    总分标准差：{class_data['总分'].std():.2f}")
    
    print("\n各班级各科平均分对比：")
    class_subject_avg = df.groupby('班级')[subjects].mean().round(2)
    print(class_subject_avg.to_string())
    
    return class_subject_avg

def analyze_gender_difference(df):
    """性别差异分析"""
    print("\n" + "=" * 60)
    print("【性别差异分析】")
    print("=" * 60)
    
    subjects = ['语文', '数学', '英语', '物理', '化学', '生物']
    
    gender_stats = df.groupby('性别').agg({
        '总分': 'mean',
        '平均分': 'mean',
        **{subj: 'mean' for subj in subjects}
    }).round(2)
    
    print("\n各性别总分及平均分：")
    print(gender_stats[['总分', '平均分']].to_string())
    
    print("\n各性别各科平均分对比：")
    gender_subject_avg = df.groupby('性别')[subjects].mean().round(2)
    print(gender_subject_avg.to_string())
    
    return gender_subject_avg

def identify_special_students(df):
    """识别特殊学生群体"""
    print("\n" + "=" * 60)
    print("【特殊学生群体识别】")
    print("=" * 60)
    
    subjects = ['语文', '数学', '英语', '物理', '化学', '生物']
    
    print("\n【高分段学生】（总分前10名）")
    top_students = df.nlargest(10, '总分')[['学号', '姓名', '班级', '总分', '平均分']]
    print(top_students.to_string(index=False))
    
    print("\n【待进步学生】（总分后10名）")
    bottom_students = df.nsmallest(10, '总分')[['学号', '姓名', '班级', '总分', '平均分']]
    print(bottom_students.to_string(index=False))
    
    print("\n【偏科学生】（某科成绩比平均分低15分以上）")
    biased_students = []
    for idx, row in df.iterrows():
        weak_subjects = []
        for subject in subjects:
            if row[subject] < df[subject].mean() - 15:
                weak_subjects.append(subject)
        if len(weak_subjects) >= 2:
            biased_students.append({
                '学号': row['学号'],
                '姓名': row['姓名'],
                '班级': row['班级'],
                '总分': row['总分'],
                '薄弱科目': ', '.join(weak_subjects)
            })
    
    if biased_students:
        biased_df = pd.DataFrame(biased_students)
        print(f"\n共发现{len(biased_df)}名偏科学生：")
        print(biased_df.to_string(index=False))
    else:
        print("\n未发现明显偏科学生")
    
    return top_students, bottom_students, biased_students

# ============================================================
# 模块五：可视化
# ============================================================

def plot_subject_distribution(df):
    """绘制各科成绩分布直方图"""
    subjects = ['语文', '数学', '英语', '物理', '化学', '生物']
    
    fig, axes = plt.subplots(2, 3, figsize=(15, 10))
    fig.suptitle('各科成绩分布直方图', fontsize=16, fontweight='bold')
    
    colors = ['#FF6B6B', '#4ECDC4', '#45B7D1', '#96CEB4', '#FFEAA7', '#DDA0DD']
    
    for idx, subject in enumerate(subjects):
        ax = axes[idx // 3, idx % 3]
        ax.hist(df[subject], bins=15, color=colors[idx], edgecolor='white', alpha=0.8)
        ax.axvline(df[subject].mean(), color='red', linestyle='--', linewidth=2, label=f'平均分: {df[subject].mean():.1f}')
        ax.axvline(60, color='green', linestyle=':', linewidth=2, label='及格线: 60')
        ax.set_title(subject, fontsize=12, fontweight='bold')
        ax.set_xlabel('分数', fontsize=10)
        ax.set_ylabel('人数', fontsize=10)
        ax.legend(fontsize=8)
        ax.grid(axis='y', alpha=0.3)
    
    plt.tight_layout()
    plt.savefig('01_各科成绩分布直方图.png', dpi=150, bbox_inches='tight')
    plt.close()
    print("\n已保存：01_各科成绩分布直方图.png")

def plot_subject_boxplot(df):
    """绘制各科成绩箱线图"""
    subjects = ['语文', '数学', '英语', '物理', '化学', '生物']
    
    fig, ax = plt.subplots(figsize=(12, 6))
    
    box_data = [df[subject] for subject in subjects]
    bp = ax.boxplot(box_data, labels=subjects, patch_artist=True)
    
    colors = ['#FF6B6B', '#4ECDC4', '#45B7D1', '#96CEB4', '#FFEAA7', '#DDA0DD']
    for patch, color in zip(bp['boxes'], colors):
        patch.set_facecolor(color)
        patch.set_alpha(0.7)
    
    ax.set_title('各科成绩箱线图', fontsize=14, fontweight='bold')
    ax.set_xlabel('科目', fontsize=12)
    ax.set_ylabel('分数', fontsize=12)
    ax.axhline(60, color='red', linestyle='--', linewidth=1.5, label='及格线(60分)')
    ax.axhline(85, color='green', linestyle='--', linewidth=1.5, label='优秀线(85分)')
    ax.legend(loc='upper right')
    ax.grid(axis='y', alpha=0.3)
    
    plt.tight_layout()
    plt.savefig('02_各科成绩箱线图.png', dpi=150, bbox_inches='tight')
    plt.close()
    print("已保存：02_各科成绩箱线图.png")

def plot_correlation_heatmap(df):
    """绘制各科相关性热力图"""
    subjects = ['语文', '数学', '英语', '物理', '化学', '生物']
    
    corr_matrix = df[subjects].corr()
    
    fig, ax = plt.subplots(figsize=(10, 8))
    
    sns.heatmap(corr_matrix, annot=True, fmt='.2f', cmap='RdYlBu_r',
                center=0, square=True, linewidths=0.5,
                annot_kws={'size': 12}, ax=ax)
    
    ax.set_title('各科成绩相关性热力图', fontsize=14, fontweight='bold', pad=15)
    
    plt.tight_layout()
    plt.savefig('03_各科成绩相关性热力图.png', dpi=150, bbox_inches='tight')
    plt.close()
    print("已保存：03_各科成绩相关性热力图.png")

def plot_class_comparison(df):
    """绘制班级成绩对比图"""
    subjects = ['语文', '数学', '英语', '物理', '化学', '生物']
    
    fig, axes = plt.subplots(1, 2, figsize=(14, 5))
    
    class_avg = df.groupby('班级')[subjects].mean()
    
    x = np.arange(len(subjects))
    width = 0.35
    
    ax1 = axes[0]
    for i, class_name in enumerate(class_avg.index):
        offset = width * (i - 0.5)
        bars = ax1.bar(x + offset, class_avg.loc[class_name], width * 0.9, 
                       label=class_name, alpha=0.8)
    
    ax1.set_title('各班级各科平均分对比', fontsize=12, fontweight='bold')
    ax1.set_xlabel('科目', fontsize=10)
    ax1.set_ylabel('平均分', fontsize=10)
    ax1.set_xticks(x)
    ax1.set_xticklabels(subjects)
    ax1.legend()
    ax1.grid(axis='y', alpha=0.3)
    
    ax2 = axes[1]
    class_total = df.groupby('班级')['总分'].agg(['mean', 'max', 'min'])
    
    x2 = np.arange(len(class_total.index))
    width2 = 0.25
    
    ax2.bar(x2 - width2, class_total['mean'], width2, label='平均总分', color='#4ECDC4')
    ax2.bar(x2, class_total['max'], width2, label='最高总分', color='#FF6B6B')
    ax2.bar(x2 + width2, class_total['min'], width2, label='最低总分', color='#45B7D1')
    
    ax2.set_title('各班级总分对比', fontsize=12, fontweight='bold')
    ax2.set_xlabel('班级', fontsize=10)
    ax2.set_ylabel('分数', fontsize=10)
    ax2.set_xticks(x2)
    ax2.set_xticklabels(class_total.index)
    ax2.legend()
    ax2.grid(axis='y', alpha=0.3)
    
    plt.tight_layout()
    plt.savefig('04_班级成绩对比.png', dpi=150, bbox_inches='tight')
    plt.close()
    print("已保存：04_班级成绩对比.png")

def plot_gender_comparison(df):
    """绘制性别差异对比图"""
    subjects = ['语文', '数学', '英语', '物理', '化学', '生物']
    
    fig, axes = plt.subplots(1, 2, figsize=(14, 5))
    
    gender_avg = df.groupby('性别')[subjects].mean()
    
    x = np.arange(len(subjects))
    width = 0.35
    
    ax1 = axes[0]
    for i, gender in enumerate(gender_avg.index):
        offset = width * (i - 0.5)
        color = '#4ECDC4' if gender == '男' else '#FF6B6B'
        ax1.bar(x + offset, gender_avg.loc[gender], width * 0.9, 
                label=gender, color=color, alpha=0.8)
    
    ax1.set_title('各性别各科平均分对比', fontsize=12, fontweight='bold')
    ax1.set_xlabel('科目', fontsize=10)
    ax1.set_ylabel('平均分', fontsize=10)
    ax1.set_xticks(x)
    ax1.set_xticklabels(subjects)
    ax1.legend()
    ax1.grid(axis='y', alpha=0.3)
    
    ax2 = axes[1]
    gender_total = df.groupby('性别')['总分'].mean()
    colors = ['#4ECDC4', '#FF6B6B']
    bars = ax2.bar(gender_total.index, gender_total, color=colors, alpha=0.8)
    
    for bar, val in zip(bars, gender_total):
        ax2.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 5,
                f'{val:.1f}', ha='center', va='bottom', fontsize=11, fontweight='bold')
    
    ax2.set_title('各性别平均总分对比', fontsize=12, fontweight='bold')
    ax2.set_xlabel('性别', fontsize=10)
    ax2.set_ylabel('平均总分', fontsize=10)
    ax2.grid(axis='y', alpha=0.3)
    
    plt.tight_layout()
    plt.savefig('05_性别差异对比.png', dpi=150, bbox_inches='tight')
    plt.close()
    print("已保存：05_性别差异对比.png")

def plot_score_level_pie(df):
    """绘制总分分数段饼图"""
    total_full = 600
    bins = [0, total_full * 0.6, total_full * 0.7, total_full * 0.85, total_full + 1]
    labels = ['不及格\n(<360分)', '及格\n(360-420分)', '良好\n(420-510分)', '优秀\n(>=510分)']
    
    df['分数段'] = pd.cut(df['总分'], bins=bins, labels=labels, right=False)
    distribution = df['分数段'].value_counts().sort_index()
    
    fig, ax = plt.subplots(figsize=(10, 8))
    
    colors = ['#FF6B6B', '#FFEAA7', '#4ECDC4', '#45B7D1']
    explode = (0.05, 0.02, 0.02, 0.05)
    
    wedges, texts, autotexts = ax.pie(distribution, labels=distribution.index,
                                       autopct=lambda pct: f'{pct:.1f}%\n({int(pct/100*sum(distribution))}人)',
                                       colors=colors, explode=explode,
                                       shadow=True, startangle=90,
                                       textprops={'fontsize': 11})
    
    for autotext in autotexts:
        autotext.set_fontsize(10)
        autotext.set_fontweight('bold')
    
    ax.set_title('总分分数段分布', fontsize=14, fontweight='bold', pad=20)
    
    plt.tight_layout()
    plt.savefig('06_总分分数段饼图.png', dpi=150, bbox_inches='tight')
    plt.close()
    print("已保存：06_总分分数段饼图.png")

def plot_top_bottom_students(df):
    """绘制高分段和待进步学生图表"""
    subjects = ['语文', '数学', '英语', '物理', '化学', '生物']
    
    fig, axes = plt.subplots(1, 2, figsize=(16, 6))
    
    top5 = df.nlargest(5, '总分')
    ax1 = axes[0]
    x = np.arange(len(subjects))
    width = 0.15
    
    for i, (_, row) in enumerate(top5.iterrows()):
        scores = [row[subj] for subj in subjects]
        ax1.bar(x + i * width, scores, width, label=f"{row['姓名']}({row['班级']})", alpha=0.8)
    
    ax1.set_title('高分段学生各科成绩（前5名）', fontsize=12, fontweight='bold')
    ax1.set_xlabel('科目', fontsize=10)
    ax1.set_ylabel('分数', fontsize=10)
    ax1.set_xticks(x + width * 2)
    ax1.set_xticklabels(subjects)
    ax1.legend(loc='upper right', fontsize=8)
    ax1.grid(axis='y', alpha=0.3)
    
    bottom5 = df.nsmallest(5, '总分')
    ax2 = axes[1]
    
    for i, (_, row) in enumerate(bottom5.iterrows()):
        scores = [row[subj] for subj in subjects]
        ax2.bar(x + i * width, scores, width, label=f"{row['姓名']}({row['班级']})", alpha=0.8)
    
    ax2.set_title('待进步学生各科成绩（后5名）', fontsize=12, fontweight='bold')
    ax2.set_xlabel('科目', fontsize=10)
    ax2.set_ylabel('分数', fontsize=10)
    ax2.set_xticks(x + width * 2)
    ax2.set_xticklabels(subjects)
    ax2.legend(loc='upper right', fontsize=8)
    ax2.grid(axis='y', alpha=0.3)
    
    plt.tight_layout()
    plt.savefig('07_高分与待进步学生对比.png', dpi=150, bbox_inches='tight')
    plt.close()
    print("已保存：07_高分与待进步学生对比.png")

def plot_comprehensive_dashboard(df, stats_df):
    """绘制综合仪表板"""
    subjects = ['语文', '数学', '英语', '物理', '化学', '生物']
    
    fig = plt.figure(figsize=(18, 12))
    
    ax1 = plt.subplot2grid((3, 4), (0, 0), colspan=2)
    x = np.arange(len(subjects))
    ax1.bar(x, stats_df['平均分'].values, color='#4ECDC4', alpha=0.8, label='平均分')
    ax1.errorbar(x, stats_df['平均分'].values, yerr=stats_df['标准差'].values/2, 
                 fmt='none', color='red', capsize=5, label='标准差范围')
    ax1.axhline(60, color='orange', linestyle='--', label='及格线')
    ax1.axhline(85, color='green', linestyle='--', label='优秀线')
    ax1.set_title('各科平均分与标准差', fontsize=11, fontweight='bold')
    ax1.set_xticks(x)
    ax1.set_xticklabels(subjects)
    ax1.legend(fontsize=8)
    ax1.grid(axis='y', alpha=0.3)
    
    ax2 = plt.subplot2grid((3, 4), (0, 2), colspan=2)
    class_avg = df.groupby('班级')['总分'].mean()
    colors = ['#FF6B6B', '#4ECDC4']
    bars = ax2.bar(class_avg.index, class_avg.values, color=colors, alpha=0.8)
    for bar, val in zip(bars, class_avg.values):
        ax2.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 3,
                f'{val:.1f}', ha='center', va='bottom', fontsize=10, fontweight='bold')
    ax2.set_title('各班级平均总分', fontsize=11, fontweight='bold')
    ax2.set_ylabel('平均总分')
    ax2.grid(axis='y', alpha=0.3)
    
    ax3 = plt.subplot2grid((3, 4), (1, 0), colspan=2)
    gender_avg = df.groupby('性别')[subjects].mean()
    x = np.arange(len(subjects))
    width = 0.35
    ax3.bar(x - width/2, gender_avg.loc['男'], width, label='男', color='#4ECDC4', alpha=0.8)
    ax3.bar(x + width/2, gender_avg.loc['女'], width, label='女', color='#FF6B6B', alpha=0.8)
    ax3.set_title('性别各科平均分对比', fontsize=11, fontweight='bold')
    ax3.set_xticks(x)
    ax3.set_xticklabels(subjects)
    ax3.legend()
    ax3.grid(axis='y', alpha=0.3)
    
    ax4 = plt.subplot2grid((3, 4), (1, 2), colspan=2)
    total_full = 600
    bins = [0, total_full * 0.6, total_full * 0.7, total_full * 0.85, total_full + 1]
    labels = ['不及格', '及格', '良好', '优秀']
    df['分数段'] = pd.cut(df['总分'], bins=bins, labels=labels, right=False)
    distribution = df['分数段'].value_counts().sort_index()
    colors = ['#FF6B6B', '#FFEAA7', '#4ECDC4', '#45B7D1']
    ax4.pie(distribution, labels=distribution.index, autopct='%1.1f%%',
            colors=colors, startangle=90, textprops={'fontsize': 9})
    ax4.set_title('总分分数段分布', fontsize=11, fontweight='bold')
    
    ax5 = plt.subplot2grid((3, 4), (2, 0), colspan=2)
    pass_rates = stats_df['及格率(%)'].values
    excellent_rates = stats_df['优秀率(%)'].values
    x = np.arange(len(subjects))
    ax5.bar(x - width/2, pass_rates, width, label='及格率', color='#4ECDC4', alpha=0.8)
    ax5.bar(x + width/2, excellent_rates, width, label='优秀率', color='#45B7D1', alpha=0.8)
    ax5.set_title('各科及格率与优秀率', fontsize=11, fontweight='bold')
    ax5.set_xticks(x)
    ax5.set_xticklabels(subjects)
    ax5.set_ylabel('百分比(%)')
    ax5.legend()
    ax5.grid(axis='y', alpha=0.3)
    
    ax6 = plt.subplot2grid((3, 4), (2, 2), colspan=2)
    corr_matrix = df[subjects].corr()
    sns.heatmap(corr_matrix, annot=True, fmt='.1f', cmap='RdYlBu_r',
                center=0, square=True, ax=ax6, annot_kws={'size': 8})
    ax6.set_title('各科相关性热力图', fontsize=11, fontweight='bold')
    
    fig.suptitle('学生成绩综合分析仪表板', fontsize=16, fontweight='bold', y=1.02)
    
    plt.tight_layout()
    plt.savefig('08_综合分析仪表板.png', dpi=150, bbox_inches='tight')
    plt.close()
    print("已保存：08_综合分析仪表板.png")

# ============================================================
# 模块六：分析总结与教学建议
# ============================================================

def generate_summary_report(df, stats_df):
    """生成分析总结报告"""
    print("\n" + "=" * 60)
    print("【成绩分析总结与教学建议】")
    print("=" * 60)
    
    subjects = ['语文', '数学', '英语', '物理', '化学', '生物']
    
    summary = f"""
╔══════════════════════════════════════════════════════════════╗
║                   学生成绩分析总结报告                        ║
╚══════════════════════════════════════════════════════════════╝

一、整体成绩概况
────────────────────────────────────────────────────────────
本次考试共{len(df)}名学生参加，涵盖2个班级，考试科目包括语文、数学、
英语、物理、化学、生物六门学科。

【总分统计】
  • 平均总分：{df['总分'].mean():.2f}分（满分600分）
  • 最高总分：{df['总分'].max()}分
  • 最低总分：{df['总分'].min()}分
  • 总分标准差：{df['总分'].std():.2f}分

【各科表现】
"""
    
    for _, row in stats_df.iterrows():
        summary += f"  • {row['科目']}：平均分{row['平均分']:.1f}，及格率{row['及格率(%)']:.1f}%，优秀率{row['优秀率(%)']:.1f}%\n"
    
    best_subject = stats_df.loc[stats_df['平均分'].idxmax(), '科目']
    worst_subject = stats_df.loc[stats_df['平均分'].idxmin(), '科目']
    
    summary += f"""
【学科分析】
  • 表现最优科目：{best_subject}（平均分{stats_df[stats_df['科目']==best_subject]['平均分'].values[0]:.1f}）
  • 有待加强科目：{worst_subject}（平均分{stats_df[stats_df['科目']==worst_subject]['平均分'].values[0]:.1f}）

二、班级对比分析
────────────────────────────────────────────────────────────
"""
    
    class_stats = df.groupby('班级')['总分'].agg(['mean', 'max', 'min'])
    for class_name in class_stats.index:
        summary += f"  • {class_name}：平均分{class_stats.loc[class_name, 'mean']:.1f}，"
        summary += f"最高{class_stats.loc[class_name, 'max']:.0f}，最低{class_stats.loc[class_name, 'min']:.0f}\n"
    
    better_class = class_stats['mean'].idxmax()
    summary += f"\n  综合来看，{better_class}整体表现较好。\n"
    
    gender_stats = df.groupby('性别')['总分'].mean()
    summary += f"""
三、性别差异分析
────────────────────────────────────────────────────────────
  • 男生平均总分：{gender_stats.get('男', 0):.2f}分
  • 女生平均总分：{gender_stats.get('女', 0):.2f}分
"""
    
    if gender_stats.get('男', 0) > gender_stats.get('女', 0):
        diff = gender_stats.get('男', 0) - gender_stats.get('女', 0)
        summary += f"  男生整体表现略优于女生，平均分差距{diff:.1f}分。\n"
    else:
        diff = gender_stats.get('女', 0) - gender_stats.get('男', 0)
        summary += f"  女生整体表现略优于男生，平均分差距{diff:.1f}分。\n"
    
    total_full = 600
    bins = [0, total_full * 0.6, total_full * 0.7, total_full * 0.85, total_full + 1]
    labels = ['不及格', '及格', '良好', '优秀']
    df['分数段'] = pd.cut(df['总分'], bins=bins, labels=labels, right=False)
    distribution = df['分数段'].value_counts().sort_index()
    
    summary += f"""
四、分数段分布
────────────────────────────────────────────────────────────
  • 优秀（≥510分）：{distribution.get('优秀', 0)}人（{distribution.get('优秀', 0)/len(df)*100:.1f}%）
  • 良好（420-510分）：{distribution.get('良好', 0)}人（{distribution.get('良好', 0)/len(df)*100:.1f}%）
  • 及格（360-420分）：{distribution.get('及格', 0)}人（{distribution.get('及格', 0)/len(df)*100:.1f}%）
  • 不及格（<360分）：{distribution.get('不及格', 0)}人（{distribution.get('不及格', 0)/len(df)*100:.1f}%）

五、教学建议
────────────────────────────────────────────────────────────
"""
    
    suggestions = []
    
    if stats_df[stats_df['科目']==worst_subject]['及格率(%)'].values[0] < 70:
        suggestions.append(f"1. 【{worst_subject}】及格率偏低，建议加强基础知识教学，可组织\n   专项辅导或课后答疑，帮助学生夯实基础。")
    
    if distribution.get('不及格', 0) > len(df) * 0.1:
        suggestions.append(f"2. 不及格学生占比{distribution.get('不及格', 0)/len(df)*100:.1f}%，建议对这些学生进行\n   个别辅导，了解其学习困难，制定针对性提升计划。")
    
    for subject in subjects:
        std = df[subject].std()
        if std > 18:
            suggestions.append(f"3. 【{subject}】成绩分化严重（标准差{std:.1f}），建议实施分层教学，\n   满足不同水平学生的学习需求。")
            break
    
    suggestions.append("4. 建议定期开展学情分析会议，及时调整教学策略，关注学生\n   学习状态变化。")
    
    suggestions.append("5. 对于偏科学生，建议各科教师协同配合，帮助学生均衡发展。")
    
    suggestions.append("6. 鼓励高分段学生发挥榜样作用，可组织学习经验分享会，\n   带动整体学习氛围。")
    
    summary += "\n".join(suggestions)
    
    summary += """

六、结语
────────────────────────────────────────────────────────────
本次考试成绩整体反映了我校学生的学习状况。希望各科教师根据分析
结果，有针对性地调整教学策略，因材施教，帮助学生取得更好的成绩。
同时，也要关注学生的心理健康，营造积极向上的学习氛围。

                        报告生成时间：2024年
                        分析工具：Python数据分析与可视化系统
"""
    
    print(summary)
    
    with open('成绩分析报告.txt', 'w', encoding='utf-8') as f:
        f.write(summary)
    print("\n报告已保存至：成绩分析报告.txt")
    
    return summary

# ============================================================
# 主程序
# ============================================================

def main():
    """主程序入口"""
    print("\n" + "=" * 60)
    print("   学生成绩数据分析与可视化系统")
    print("   Student Grade Analysis & Visualization System")
    print("=" * 60)
    
    print("\n[1/7] 生成模拟数据...")
    df = generate_student_data()
    
    print("\n[2/7] 数据概况查看...")
    display_data_overview(df)
    
    print("\n[3/7] 数据清洗...")
    df = clean_data(df)
    
    print("\n[4/7] 计算统计指标...")
    stats_df = calculate_statistics(df)
    
    print("\n[5/7] 分析分数分布...")
    distribution = analyze_score_distribution(df)
    
    print("\n[6/7] 班级对比分析...")
    class_comparison = analyze_class_comparison(df)
    
    print("\n[7/7] 性别差异分析...")
    gender_analysis = analyze_gender_difference(df)
    
    print("\n[8/8] 特殊学生识别...")
    top_students, bottom_students, biased_students = identify_special_students(df)
    
    print("\n" + "=" * 60)
    print("【开始生成可视化图表】")
    print("=" * 60)
    
    plot_subject_distribution(df)
    plot_subject_boxplot(df)
    plot_correlation_heatmap(df)
    plot_class_comparison(df)
    plot_gender_comparison(df)
    plot_score_level_pie(df)
    plot_top_bottom_students(df)
    plot_comprehensive_dashboard(df, stats_df)
    
    print("\n" + "=" * 60)
    print("【生成分析报告】")
    print("=" * 60)
    generate_summary_report(df, stats_df)
    
    df.to_excel('学生成绩数据.xlsx', index=False)
    print("\n原始数据已保存至：学生成绩数据.xlsx")
    
    print("\n" + "=" * 60)
    print("   分析完成！所有文件已生成。")
    print("=" * 60)
    print("\n生成的文件列表：")
    print("  1. 01_各科成绩分布直方图.png")
    print("  2. 02_各科成绩箱线图.png")
    print("  3. 03_各科成绩相关性热力图.png")
    print("  4. 04_班级成绩对比.png")
    print("  5. 05_性别差异对比.png")
    print("  6. 06_总分分数段饼图.png")
    print("  7. 07_高分与待进步学生对比.png")
    print("  8. 08_综合分析仪表板.png")
    print("  9. 成绩分析报告.txt")
    print("  10. 学生成绩数据.xlsx")

if __name__ == '__main__':
    main()
