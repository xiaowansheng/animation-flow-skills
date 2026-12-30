
# **AnimFlow Skills**

**AI Animation Production Skills Framework**

Complete Product & Technical Design Specification

v1.0.0

1 Master Skill

12 Specialized Skills

8 Skill Packs

Skills Only

# **文档目录**

1. 项目概述与产品定位
2. 产品设计原则
3. 整体 Skills 架构
4. Master Skill 总控设计
5. Specialized Skills 专业技能设计
6. Skill Registry 技能注册机制
7. 统一数据协议
8. Skills 协作和执行规范
9. 质量控制机制
10. 文件和目录结构
11. Skill 编写标准
12. 测试和验收标准
13. 开发路线图
14. 版本管理与扩展规范
15. 最终项目交付标准

# **1. 项目概述**

## **1.1 项目名称**

AnimFlow Skills

## **1.2 项目定位**

AnimFlow Skills 是一套面向 AI Agent 的模块化动画制作技能体系。

它通过一个总控 Skill 和多个专业子 Skill，将动画制作过程拆解为可理解、可组合、可执行、可验证的标准化任务。

覆盖完整动画生产流程：

01

**创意开发**

Idea Development

02

**故事创作**

Story Writing

03

**剧本创作**

Script Writing

04

**分镜设计**

Storyboard

05

**角色设计**

Character Design

06

**场景设计**

Scene Design

07

**视觉生成**

Image Generation

08

**动画规划**

Animation Planning

09

**视频生成**

Video Generation

10

**质量检查**

Video Review

项目的目标不是提供一套固定的动画生成提示词，而是形成一套具备专业分工和统一规范的 AI 动画制作能力库。

## **1.3 项目目标**

- 让 AI Agent 能够理解动画制作任务。
- 让 Agent 根据任务自动选择合适的 Skills。
- 让不同 Skills 使用统一的数据结构。
- 让上游创作结果可以被下游技能直接使用。
- 让生成过程可以检查、修改和重新执行。
- 让技能能够适配不同 Agent 平台和模型。
- 让整个技能库可以持续扩展。

## **1.4 当前版本范围**

**包含内容**

In Scope

- 1 个 Master Skill。
- 12 个专业子 Skills。
- 8 个 Skill Packs。
- Skill Registry。
- 统一数据 Schema。
- Prompt 和生成任务规范。
- 质量检查标准。
- 示例、测试和文档。

  **不包含内容**

  Out of Scope
- 独立 Agent Runtime。
- Agent 自动调度服务。
- Web 或桌面工作台。
- 可视化工作流编辑器。
- 动画时间轴和场景编辑器。
- 图像、视频模型推理服务。
- Blender、ComfyUI 等软件连接器的具体实现。
- 云渲染、资产托管和用户管理系统。

# **2. 产品设计原则**

## **2.1 Master + Specialized Skills**

采用一个总控 Skill 管理多个专业子技能。

- Master Skill 负责协调。
- 子 Skills 负责专业任务。
- Shared Schemas 负责统一数据。
- Registry 负责技能发现和索引。
- Tests 负责验证技能质量。

## **2.2 Single Responsibility**

每个 Skill 只负责明确的任务。

例如：

- story-writing 负责故事。
- script-writing 负责剧本。
- storyboard-generation 负责分镜。
- shot-planning 负责镜头语言。

不允许一个 Skill 无限制地包揽多个专业任务。

## **2.3 Model Agnostic**

不绑定特定模型。

例如 image-generation 可以根据宿主能力使用不同图像生成服务，但 Skill 的输入和输出规范不应依赖某个供应商的专有格式。

## **2.4 Tool Agnostic**

不绑定某个动画软件。

Skills 定义任务要求，不假设执行环境一定具有 Blender、ComfyUI 或某个视频模型。

## **2.5 Structured Output First**

所有需要传递给其他 Skills 的核心结果，都应优先采用结构化数据。

自然语言用于创意描述，JSON 用于任务交换和数据传递。

## **2.6 Human-in-the-loop**

以下重要节点应支持人工确认：

- 故事方向。
- 剧本。
- 角色设定。
- 分镜。
- 最终视频。

人工确认可以由宿主 Agent 实现，Skill 负责声明哪些结果建议确认。

## **2.7 Incremental Revision**

修改某个角色时，不应该默认重新生成整个动画项目。

Master Skill 应识别受影响的下游结果，并建议仅重新执行相关 Skills。

# **3. 整体 Skills 架构**

## **3.1 系统结构**

Master Skill

# **animflow-orchestrator**

**动画制作总控**

理解需求、规划任务、选择技能、管理依赖、质量检查、迭代修改

**Creative**

创意、故事、剧本

3 Skills

**Storyboard**

分镜、镜头规划

2 Skills

**Character**

角色设计、一致性

2 Skills

**Scene**

场景设计

1 Skill

**Animation**

动画规划

1 Skill

**Production**

图像、视频、检查

3 Skills

**Shared Resources**

Schemas · Templates · References · Examples · Registry

**Animation Project Data**

Project · Story · Script · Character · Scene · Shot · Animation · Assets

## **3.2 Skill 数量规划**

| 层级         | 数量     | 作用         |
| ---------- | ------ | ---------- |
| Master     | 1      | 总体协调       |
| Creative   | 3      | 创意和剧本      |
| Storyboard | 2      | 分镜和镜头      |
| Character  | 2      | 角色         |
| Scene      | 1      | 场景         |
| Animation  | 1      | 动画规划       |
| Production | 3      | 图像、视频、质量   |
| **合计**     | **13** | **1 + 12** |

这里将 8 个 Skill Pack 统一保留为分类体系：Production 3 个，Creative 3 个，Storyboard 2 个，Character 2 个，Scene 1 个，Animation 1 个；另设 Master 分类。

# **4. Master Skill 总控设计**

## **4.1 基本信息**

| 字段       | 定义                            |
| -------- | ----------------------------- |
| Name     | animflow-orchestrator         |
| Category | master                        |
| Version  | 1.0.0                         |
| Role     | Animation Production Director |
| Scope    | 全局任务协调                        |
| Inputs   | 用户需求、项目上下文                    |
| Outputs  | 制作计划、执行结果汇总                   |

## **4.2 核心职责**

Master Skill 负责以下 10 项工作：

1. 需求理解。
2. 项目目标提取。
3. 制作任务规划。
4. Skill 发现和选择。
5. Skill 依赖分析。
6. 输入输出数据传递。
7. 项目上下文维护。
8. 阶段质量检查。
9. 修改和重执行规划。
10. 最终结果汇总。

## **4.3 Master Skill 工作流程**

1. **Understand**

   理解用户要求，提取制作目标、风格、时长和限制条件。
2. **Analyze**

   判断需要哪些专业技能，识别已存在的项目资产。
3. **Plan**

   创建任务计划、依赖关系和人工审批节点。
4. **Select**

   根据 Registry 选择对应子 Skill。
5. **Execute**

   在宿主 Agent 支持的情况下加载并执行子 Skill。
6. **Validate**

   检查输出数据、创意质量和上下文一致性。
7. **Revise**

   根据问题修改相关结果，确定需要重新执行的任务。
8. **Deliver**

   汇总项目数据、资产、检查报告和剩余事项。

## **4.4 Skill 选择规则**

Master Skill 应采用最小必要技能原则。

例如：

| 用户需求    | 需要调用的 Skills                        |
| ------- | ----------------------------------- |
| 写一个动画故事 | idea-development、story-writing      |
| 写动画剧本   | script-writing                      |
| 生成分镜    | storyboard-generation、shot-planning |
| 设计角色    | character-design                    |
| 检查角色一致性 | character-consistency               |
| 设计场景    | scene-design                        |
| 生成角色图   | character-design、image-generation   |
| 制作完整动画  | 根据完整流程选择多个 Skills                   |
| 检查视频    | video-review-and-export             |

如果用户已经提供剧本，不应强制重新执行 idea-development 和 story-writing。

## **4.5 任务计划规范**

Master Skill 应生成统一的生产计划。

```json
{
  "plan_id": "plan_001",
  "project_id": "project_001",
  "objective": "Create a 30-second 2D animation",
  "tasks": [
    {
      "task_id": "task_001",
      "skill": "idea-development",
      "purpose": "Develop the animation concept",
      "inputs": {},
      "outputs": ["idea"],
      "dependencies": [],
      "approval_required": false
    },
    {
      "task_id": "task_002",
      "skill": "story-writing",
      "purpose": "Write the story",
      "inputs": {
        "idea": "task_001.idea"
      },
      "outputs": ["story"],
      "dependencies": ["task_001"],
      "approval_required": true
    }
  ]
}
```

## **4.6 并行规则**

允许独立任务并行：

- 角色设计与场景设计可以并行。
- 分镜规划与部分视觉概念开发可以并行。
- 多个独立镜头的生成可以并行。

必须等待依赖：

- 剧本需要故事结果。
- 角色一致性检查需要角色设定。
- 视频生成需要镜头、视觉参考及动画要求。
- 最终视频检查需要视频资产。

## **4.7 人工审批规则**

建议设置四级审批：

| 级别 | 内容      | 建议策略 |
| -- | ------- | ---- |
| P0 | 创意和故事   | 建议确认 |
| P1 | 角色和视觉风格 | 建议确认 |
| P2 | 分镜和镜头   | 建议确认 |
| P3 | 最终视频    | 建议确认 |

用户明确授权自动制作时，可按照宿主 Agent 的权限跳过部分审批，但不应伪造用户批准。

## **4.8 Master Skill 文件**

```plaintext
skills/master/animflow-orchestrator/
├── SKILL.md
├── references/
│   ├── skill-registry.md
│   ├── orchestration-rules.md
│   ├── production-pipeline.md
│   ├── quality-gates.md
│   └── revision-rules.md
├── templates/
│   ├── production-plan.json
│   └── production-report.json
└── examples/
    ├── full-animation-project.md
    ├── character-only-project.md
    └── storyboard-only-project.md
```

# **5. Specialized Skills 专业技能设计**

当前正式定义 12 个专业子技能。

## **5.1 Skill 01 — idea-development**

Creative

**定位：** 动画创意开发。

**目标：** 将用户的原始想法转化为完整、清晰、可制作的动画创意方案。

**适用场景：**

- 用户只有一个初步创意。
- 需要生成多个故事方向。
- 需要确定动画题材、主题和受众。
- 需要评估创意是否适合短动画。

**输入：**

| 字段               | 类型     | 必须 |
| ---------------- | ------ | -- |
| user_idea        | string | 是  |
| genre            | string | 否  |
| target_audience  | string | 否  |
| duration_seconds | number | 否  |
| visual_style     | string | 否  |
| tone             | string | 否  |
| constraints      | array  | 否  |

**执行步骤：**

1. 分析用户想法。
2. 提取核心主题。
3. 确定目标受众。
4. 确定题材与情绪。
5. 设计故事冲突。
6. 提供创意方向。
7. 评估动画制作可行性。
8. 输出结构化创意方案。

**输出 Schema：**

```json
{
  "idea_id": "idea_001",
  "title": "The Little Cat",
  "logline": "A little cat searches for a friend in a forest.",
  "theme": "Friendship",
  "genre": "Adventure",
  "target_audience": "Children",
  "tone": "Warm and playful",
  "visual_style": "2D cartoon",
  "duration_seconds": 30,
  "main_characters": ["character_cat"],
  "story_conflict": "The cat gets lost.",
  "story_goal": "Find a new friend.",
  "creative_direction": "A warm story about friendship."
}
```

**质量标准：**

- 主题明确。
- 冲突清晰。
- 有视觉表现空间。
- 时长符合预期。
- 不违背用户限制。

## **5.2 Skill 02 — story-writing**

Creative

**定位：** 动画故事创作。

**目标：** 将创意扩展为完整的故事结构。

**输入：**

- idea
- characters
- genre
- duration_seconds
- tone
- visual_style

**执行步骤：**

1. 分析创意。
2. 建立故事背景。
3. 确定主角目标。
4. 设计主要冲突。
5. 规划故事发展。
6. 设计高潮。
7. 设计结局。
8. 检查叙事完整性和时长。

**输出 Schema：**

```json
{
  "story_id": "story_001",
  "title": "The Little Cat",
  "synopsis": "A little cat gets lost in a forest.",
  "acts": [
    {
      "act_id": "act_001",
      "name": "Beginning",
      "description": "The cat enters the forest.",
      "duration_frames": 192
    },
    {
      "act_id": "act_002",
      "name": "Conflict",
      "description": "The cat encounters obstacles.",
      "duration_frames": 336
    },
    {
      "act_id": "act_003",
      "name": "Resolution",
      "description": "The cat finds a friend.",
      "duration_frames": 192
    }
  ],
  "ending": "The cat finds friendship."
}
```

**质量标准：**

- 故事有完整结构。
- 主角目标清楚。
- 冲突有推动作用。
- 情节合理。
- 时长符合项目要求。

## **5.3 Skill 03 — script-writing**

Creative

**定位：** 动画剧本创作。

**目标：** 将故事转化为能够指导分镜和动画制作的剧本。

**输入：**

- story
- characters
- scenes
- duration_frames
- fps
- dialogue_language
- target_audience

**执行步骤：**

1. 解析故事。
2. 划分场景。
3. 确定场景目标。
4. 编写角色动作。
5. 编写对白。
6. 编写旁白。
7. 添加声音提示。
8. 分配场景时长。
9. 检查逻辑和完整性。

**输出 Schema：**

```json
{
  "script_id": "script_001",
  "title": "The Little Cat",
  "fps": 24,
  "scenes": [
    {
      "scene_id": "scene_001",
      "location": "Forest",
      "time_of_day": "Day",
      "duration_frames": 192,
      "action": "A little cat walks through the forest.",
      "dialogue": [
        {
          "character_id": "character_cat",
          "text": "Where is everyone?",
          "type": "dialogue"
        }
      ],
      "sound_cues": ["Birds singing"]
    }
  ]
}
```

**质量标准：**

- 场景划分清楚。
- 动作可视化。
- 对白自然。
- 角色行为符合设定。
- 时长分配合理。

## **5.4 Skill 04 — storyboard-generation**

Storyboard

**定位：** 动画分镜生成。

**目标：** 将剧本拆解为一系列视觉镜头。

**输入：**

- script
- visual_style
- characters
- scenes
- aspect_ratio
- fps

**执行步骤：**

1. 分析剧本。
2. 识别场景变化。
3. 识别动作节点。
4. 划分镜头。
5. 设计镜头构图。
6. 规划角色位置。
7. 规划镜头衔接。
8. 输出结构化分镜。

**输出 Schema：**

```json
{
  "storyboard_id": "storyboard_001",
  "aspect_ratio": "16:9",
  "shots": [
    {
      "shot_id": "shot_001",
      "scene_id": "scene_001",
      "duration_frames": 96,
      "shot_type": "wide_shot",
      "camera_angle": "eye_level",
      "visual_description": "A little cat walks into a forest.",
      "character_ids": ["character_cat"],
      "environment_id": "forest_001",
      "action": "walking"
    }
  ]
}
```

**质量标准：**

- 镜头能够表现剧本内容。
- 构图合理。
- 镜头衔接自然。
- 角色和场景引用正确。
- 时长合理。

## **5.5 Skill 05 — shot-planning**

Storyboard

**定位：** 专业镜头规划。

**目标：** 将分镜进一步转化为可执行的摄像机和构图要求。

**输入：**

- storyboard
- shot_description
- visual_style
- camera_preferences
- duration_frames

**执行步骤：**

1. 分析镜头叙事目的。
2. 选择景别。
3. 确定摄像机角度。
4. 规划摄像机运动。
5. 规划主体位置。
6. 设计前景、中景和背景。
7. 设计镜头视觉重点。
8. 输出镜头执行描述。

**输出 Schema：**

```json
{
  "shot_id": "shot_001",
  "camera_plan": {
    "shot_type": "wide_shot",
    "angle": "eye_level",
    "movement": "slow_pan",
    "movement_direction": "left_to_right",
    "focus_target": "character_cat"
  },
  "composition": {
    "subject_position": "left_center",
    "foreground": "grass",
    "midground": "cat",
    "background": "forest"
  },
  "continuity": {
    "previous_shot": null,
    "next_shot": "shot_002"
  },
  "generation_description": "A cinematic wide shot..."
}
```

**质量标准：**

- 镜头运动有明确目的。
- 主体位置合理。
- 镜头之间空间关系连续。
- 不擅自增加剧情内容。

## **5.6 Skill 06 — character-design**

Character

**定位：** 动画角色设计。

**目标：** 建立适合动画制作的完整角色设定。

**输入：**

- character_description
- personality
- story_context
- visual_style
- species
- costume_preferences
- reference_images

**执行步骤：**

1. 分析角色定位。
2. 提取性格。
3. 设计轮廓。
4. 设计体型。
5. 设计服装。
6. 设计配色。
7. 确定标志性特征。
8. 规划三视图。
9. 规划表情和姿势。
10. 输出角色设定。

**输出 Schema：**

```json
{
  "character_id": "character_cat",
  "name": "Little Cat",
  "role": "Protagonist",
  "species": "Cat",
  "personality": ["Curious", "Friendly", "Brave"],
  "appearance": {
    "body_shape": "Small and round",
    "fur_color": "Orange",
    "eye_color": "Green",
    "distinctive_features": [
      "White chest",
      "Small red scarf"
    ]
  },
  "color_palette": [
    "#F4A340",
    "#FFFFFF",
    "#D94B40"
  ],
  "design_views": ["front", "side", "back"],
  "expressions": [
    "happy",
    "sad",
    "surprised",
    "angry"
  ],
  "visual_style": "2D cartoon"
}
```

**质量标准：**

- 轮廓有辨识度。
- 角色特征明确。
- 服装和配色统一。
- 设计适合动画表现。
- 角色属性可以复用。

## **5.7 Skill 07 — character-consistency**

Character

**定位：** 角色视觉一致性。

**目标：** 确保角色在不同镜头、姿势和视频片段中保持身份稳定。

**输入：**

- character_profile
- reference_images
- target_shot
- target_pose
- target_expression
- target_costume

**执行步骤：**

1. 读取角色设定。
2. 提取核心身份特征。
3. 检查目标画面。
4. 比对体型、颜色和服装。
5. 识别差异。
6. 判断是否为合理变化。
7. 生成修正约束。
8. 输出检查报告。

**输出 Schema：**

```json
{
  "character_id": "character_cat",
  "identity_constraints": {
    "fur_color": "orange",
    "eye_color": "green",
    "body_shape": "small_and_round",
    "accessories": ["red_scarf"]
  },
  "consistency_checks": [
    {
      "attribute": "fur_color",
      "expected": "orange",
      "priority": "high"
    },
    {
      "attribute": "accessories",
      "expected": "red_scarf",
      "priority": "high"
    }
  ],
  "generation_constraints": [
    "Preserve the original character identity.",
    "Do not change the fur color.",
    "Keep the red scarf."
  ]
}
```

**质量标准：**

- 核心身份稳定。
- 合理的姿态变化不会被误判。
- 服装变化有依据。
- 不引入未经确认的角色设定变化。

## **5.8 Skill 08 — scene-design**

Scene

**定位：** 动画场景设计。

**目标：** 设计符合故事和分镜要求的环境、背景和空间布局。

**输入：**

- scene_description
- story_context
- visual_style
- time_of_day
- environment_type
- character_requirements
- aspect_ratio

**执行步骤：**

1. 分析场景剧情作用。
2. 确定环境类型。
3. 设计空间结构。
4. 规划前景、中景和背景。
5. 设计颜色。
6. 设计光照。
7. 规划角色活动区域。
8. 输出场景设定。

**输出 Schema：**

```json
{
  "scene_id": "forest_001",
  "name": "Enchanted Forest",
  "environment_type": "forest",
  "time_of_day": "day",
  "visual_style": "2D cartoon",
  "atmosphere": "Warm and magical",
  "layout": {
    "foreground": ["grass", "flowers"],
    "midground": ["trees", "walking_path"],
    "background": ["distant_trees", "sky"]
  },
  "lighting": {
    "type": "soft_daylight",
    "direction": "top_left"
  },
  "color_palette": [
    "#83B96C",
    "#B9D99B",
    "#E9D9A6"
  ],
  "character_placement": ["center_path"]
}
```

**质量标准：**

- 场景与故事匹配。
- 空间关系明确。
- 色彩统一。
- 留有角色活动空间。
- 不同镜头保持环境连续性。

## **5.9 Skill 09 — image-generation**

Production

**定位：** 图像生成任务规划与质量检查。

**目标：** 将创作设定转换为图像生成任务，并对结果进行验收。

**输入：**

- image_purpose
- visual_description
- visual_style
- reference_images
- character_constraints
- scene_constraints
- aspect_ratio
- quality_requirements

**支持任务：**

- 角色概念图。
- 角色三视图。
- 角色表情图。
- 场景背景图。
- 道具设计图。
- 分镜图。
- 图像修改。
- 图像扩展。

**执行步骤：**

1. 确定图像用途。
2. 获取相关项目设定。
3. 提取视觉主体。
4. 设计构图。
5. 加入角色约束。
6. 加入场景约束。
7. 编写生成描述。
8. 声明参考素材。
9. 交由宿主能力执行。
10. 检查结果。
11. 输出资产信息。

**输出 Schema：**

```json
{
  "generation_id": "image_gen_001",
  "image_purpose": "character_design",
  "prompt": "A cute orange cat character...",
  "negative_constraints": [
    "Do not change the orange fur color",
    "Do not remove the red scarf"
  ],
  "aspect_ratio": "1:1",
  "reference_assets": [],
  "result": {
    "asset_id": "asset_cat_001",
    "file_uri": "assets/cat.png",
    "status": "completed"
  },
  "quality_check": {
    "passed": true,
    "issues": []
  }
}
```

**质量标准：**

- 内容符合描述。
- 风格符合项目要求。
- 角色约束得到遵守。
- 画幅正确。
- 输出文件有效。

## **5.10 Skill 10 — animation-planning**

Animation

**定位：** 动画动作和关键帧规划。

**目标：** 将分镜转化为结构化的动画执行方案。

**输入：**

- storyboard
- shot_plan
- character_profiles
- scene_design
- duration_frames
- fps
- motion_style

**执行步骤：**

1. 分析镜头动作。
2. 确定动作主体。
3. 拆解动作阶段。
4. 规划动作时长。
5. 生成关键帧。
6. 确定插值方式。
7. 规划摄像机运动。
8. 检查连续性。
9. 输出动画计划。

**输出 Schema：**

```json
{
  "animation_id": "animation_001",
  "shot_id": "shot_001",
  "fps": 24,
  "duration_frames": 96,
  "motions": [
    {
      "motion_id": "motion_001",
      "character_id": "character_cat",
      "action": "walking",
      "start_frame": 0,
      "end_frame": 72,
      "keyframes": [
        {
          "frame": 0,
          "pose": "standing"
        },
        {
          "frame": 24,
          "pose": "left_step"
        },
        {
          "frame": 48,
          "pose": "right_step"
        },
        {
          "frame": 72,
          "pose": "standing"
        }
      ],
      "interpolation": "smooth"
    }
  ],
  "camera_animation": {
    "type": "pan",
    "start_frame": 0,
    "end_frame": 96,
    "direction": "left_to_right"
  }
}
```

**质量标准：**

- 动作符合角色行为。
- 关键帧顺序正确。
- 动作时长合理。
- 插值符合运动要求。
- 镜头运动符合分镜。

## **5.11 Skill 11 — video-generation**

Production

**定位：** 视频生成任务规划和结果检查。

**目标：** 将镜头和动画方案转换为视频生成任务。

**输入：**

- shot_plan
- animation_plan
- character_references
- scene_references
- start_frame
- end_frame
- duration_frames
- fps
- aspect_ratio

**执行步骤：**

1. 读取镜头规划。
2. 检查参考图像。
3. 检查角色约束。
4. 读取动作规划。
5. 生成视频任务描述。
6. 定义镜头运动。
7. 定义开始和结束画面要求。
8. 交由宿主视频生成能力执行。
9. 检查生成结果。
10. 输出视频资产。

**输出 Schema：**

```json
{
  "video_generation_id": "video_gen_001",
  "shot_id": "shot_001",
  "prompt": "A small orange cat walks through a magical forest...",
  "reference_assets": [
    "asset_cat_001",
    "asset_forest_001"
  ],
  "duration_frames": 96,
  "fps": 24,
  "aspect_ratio": "16:9",
  "motion_requirements": [
    "Natural walking motion",
    "Stable character appearance",
    "Smooth camera movement"
  ],
  "result": {
    "asset_id": "video_001",
    "file_uri": "assets/shot_001.mp4",
    "status": "completed"
  }
}
```

**质量标准：**

- 镜头符合描述。
- 角色视觉身份稳定。
- 动作符合规划。
- 视频技术参数合理。
- 不存在严重画面破坏。

## **5.12 Skill 12 — video-review-and-export**

Production

**定位：** 视频质量检查与导出规范。

**目标：** 检查视频素材，输出问题报告和成片导出配置。

**输入：**

- video_assets
- storyboard
- character_profiles
- animation_plan
- target_resolution
- target_fps
- export_format

**执行步骤：**

1. 检查文件有效性。
2. 检查视频参数。
3. 检查分辨率。
4. 检查帧率。
5. 检查时长。
6. 检查镜头内容。
7. 检查角色一致性。
8. 检查动作连续性。
9. 检查镜头衔接。
10. 输出质量报告。
11. 生成导出配置。

**输出 Schema：**

```json
{
  "review_id": "review_001",
  "asset_id": "video_001",
  "technical_check": {
    "file_valid": true,
    "resolution": "1920x1080",
    "fps": 24,
    "duration_frames": 96
  },
  "visual_check": {
    "character_consistency": "passed",
    "scene_consistency": "passed",
    "motion_quality": "needs_review",
    "composition": "passed"
  },
  "issues": [
    {
      "severity": "medium",
      "category": "motion",
      "description": "The walking motion appears unnatural.",
      "suggestion": "Regenerate the affected segment."
    }
  ],
  "export": {
    "format": "mp4",
    "resolution": "1920x1080",
    "fps": 24,
    "status": "ready_for_export"
  }
}
```

**质量标准：**

- 视频文件有效。
- 视频参数符合要求。
- 内容符合分镜。
- 角色和场景连续。
- 问题报告完整。
- 导出配置明确。

# **6. Skill Registry 技能注册机制**

## **6.1 设计目的**

Registry 是整个技能库的索引。

Master Skill 可以通过它识别可用技能，而不是在不同文件中重复维护技能列表。

## **6.2 注册信息**

每个 Skill 必须提供：

| 字段           | 说明          |
| ------------ | ----------- |
| name         | 唯一技能名称      |
| version      | 技能版本        |
| category     | 所属分类        |
| description  | 技能描述        |
| path         | SKILL.md 路径 |
| inputs       | 输入类型        |
| outputs      | 输出类型        |
| dependencies | 依赖技能        |
| tags         | 检索标签        |
| approval     | 是否建议人工确认    |

## **6.3 Registry 示例**

```json
{
  "registry_version": "1.0.0",
  "master_skill": "animflow-orchestrator",
  "skills": [
    {
      "name": "idea-development",
      "version": "1.0.0",
      "category": "creative",
      "path": "skills/creative/idea-development/SKILL.md",
      "inputs": ["user_idea"],
      "outputs": ["idea"],
      "dependencies": [],
      "approval": false
    },
    {
      "name": "story-writing",
      "version": "1.0.0",
      "category": "creative",
      "path": "skills/creative/story-writing/SKILL.md",
      "inputs": ["idea"],
      "outputs": ["story"],
      "dependencies": ["idea-development"],
      "approval": true
    },
    {
      "name": "script-writing",
      "version": "1.0.0",
      "category": "creative",
      "path": "skills/creative/script-writing/SKILL.md",
      "inputs": ["story"],
      "outputs": ["script"],
      "dependencies": ["story-writing"],
      "approval": true
    }
  ]
}
```

## **6.4 Registry 管理原则**

- 每个 Skill 只注册一次。
- 名称必须唯一。
- 路径必须有效。
- 依赖关系必须存在。
- 不允许循环依赖。
- Schema 引用必须有效。
- 修改 Skill 时同步更新 Registry。

建议文件：

```plaintext
shared/skill-registry.json
```

# **7. 统一数据协议**

## **7.1 数据设计原则**

1. 使用稳定 ID。
2. 使用 JSON 传递结构化数据。
3. 统一 schema_version。
4. 统一资产引用。
5. 统一时间单位。
6. 保留项目上下文。
7. 保留来源和版本。
8. 允许扩展 metadata。

## **7.2 Project Schema**

```json
{
  "schema_version": "1.0.0",
  "project": {
    "id": "project_001",
    "name": "The Little Cat",
    "description": "A short 2D animation",
    "visual_style": "2d_cartoon",
    "fps": 24,
    "duration_frames": 720,
    "aspect_ratio": "16:9"
  },
  "assets": [],
  "characters": [],
  "scenes": [],
  "shots": [],
  "metadata": {}
}
```

## **7.3 Asset Schema**

```json
{
  "asset_id": "asset_001",
  "asset_type": "character_design",
  "name": "Little Cat",
  "description": "A small orange cat",
  "file_uri": "assets/cat.png",
  "mime_type": "image/png",
  "version": 1,
  "source_skill": "character-design",
  "source_task_id": "task_001",
  "metadata": {}
}
```

## **7.4 Character Schema**

```json
{
  "character_id": "character_cat",
  "name": "Little Cat",
  "visual_style": "2d_cartoon",
  "appearance": {
    "body_shape": "small_round",
    "main_color": "orange",
    "eye_color": "green"
  },
  "identity_constraints": [],
  "reference_assets": [],
  "metadata": {}
}
```

## **7.5 Scene Schema**

```json
{
  "scene_id": "scene_001",
  "name": "Forest",
  "environment_type": "forest",
  "visual_style": "2d_cartoon",
  "layout": {
    "foreground": [],
    "midground": [],
    "background": []
  },
  "reference_assets": [],
  "metadata": {}
}
```

## **7.6 Shot Schema**

```json
{
  "shot_id": "shot_001",
  "scene_id": "scene_001",
  "duration_frames": 96,
  "fps": 24,
  "camera": {
    "shot_type": "wide_shot",
    "angle": "eye_level",
    "movement": "static"
  },
  "character_ids": ["character_cat"],
  "description": "A cat walks through the forest.",
  "assets": []
}
```

## **7.7 Animation Schema**

```json
{
  "animation_id": "animation_001",
  "shot_id": "shot_001",
  "fps": 24,
  "duration_frames": 96,
  "motions": [
    {
      "motion_id": "motion_001",
      "character_id": "character_cat",
      "property": "position.x",
      "keyframes": [
        {
          "frame": 0,
          "value": 100
        },
        {
          "frame": 24,
          "value": 200
        }
      ],
      "interpolation": "linear"
    }
  ]
}
```

## **7.8 时间规范**

所有关键帧和镜头时间统一使用整数帧。

例如：

- FPS = 24。
- 30 秒 = 720 帧。
- 4 秒 = 96 帧。
- 1 秒 = 24 帧。

不建议使用浮点秒作为关键帧的核心存储单位。

## **7.9 数据兼容规范**

每个 Schema 应当具有：

- schema_version。
- 必须字段。
- 可选字段。
- 类型约束。
- 默认值规则。
- 扩展字段规则。

建议所有 JSON Schema 使用 Draft 2020-12。

# **8. Skills 协作与执行规范**

## **8.1 协作原则**

Skills 之间通过标准化输出进行协作。

例如：

`idea-development` 输出 idea。

`story-writing` 读取 idea，输出 story。

`script-writing` 读取 story，输出 script。

后续技能依次使用相应结构化结果。

Skill 不应该依赖前一个 Skill 的对话历史才能正常工作。

## **8.2 完整工作流程**

## **完整动画生产流程**

**Master：需求理解和生产计划**

**Creative**

idea-development → story-writing → script-writing

**Storyboard**

storyboard-generation → shot-planning

**Character**

character-design → character-consistency

**Scene**

scene-design

**Production**

image-generation

**Animation**

animation-planning

**Video Production**

video-generation → video-review-and-export

**Master：结果汇总和交付**

## **8.3 上下文传递规则**

每个 Skill 只接收与自身任务相关的上下文。

例如 image-generation 不需要重新接收完整剧本，只需要：

- 目标角色信息。
- 目标场景信息。
- 当前镜头信息。
- 视觉风格。
- 参考资产。
- 图像生成参数。

这样可以减少重复上下文和不必要的信息干扰。

## **8.4 资产引用规则**

所有资产通过稳定 ID 引用。

例如：

```json
{
  "character_id": "character_cat",
  "reference_assets": [
    "asset_cat_front",
    "asset_cat_side"
  ]
}
```

不要在每次 Skill 调用中复制完整角色设定和所有图像数据。

## **8.5 任务失败规则**

当子技能执行失败：

1. 记录错误。
2. 判断错误类型。
3. 检查是否可以补充输入。
4. 判断是否需要重试。
5. 不删除已成功的上游结果。
6. 不伪造成功输出。
7. 将问题反馈给 Master Skill。

## **8.6 修改和重执行规则**

例如用户修改角色围巾颜色：

- character-design：修改角色设定。
- character-consistency：更新角色约束。
- image-generation：重新生成相关参考图。
- video-generation：判断受影响镜头是否需要重生成。
- video-review-and-export：重新检查受影响结果。

不应重新执行 story-writing 等不受影响的任务。

# **9. 质量控制机制**

## **9.1 质量控制分层**

| 层级               | 检查内容              | 责任               |
| ---------------- | ----------------- | ---------------- |
| Skill Level      | 单个 Skill 输出质量     | 子 Skill          |
| Data Level       | JSON 和 Schema 正确性 | 共享规范             |
| Context Level    | 上下文是否一致           | Master           |
| Production Level | 制作阶段质量            | Master + 子 Skill |
| Final Level      | 最终结果完整性           | Master           |

## **9.2 质量检查维度**

每个 Skill 需要根据任务设置独立检查项。

统一基础指标：

- Accuracy：任务准确度。
- Completeness：完整性。
- Consistency：上下文一致性。
- Constraint Compliance：约束遵守程度。
- Schema Validity：数据结构有效性。
- Reusability：跨项目复用性。

## **9.3 统一质量报告**

```json
{
  "review_id": "review_001",
  "skill_name": "character-design",
  "status": "passed",
  "checks": [
    {
      "name": "appearance_completeness",
      "status": "passed"
    },
    {
      "name": "color_consistency",
      "status": "passed"
    },
    {
      "name": "style_compliance",
      "status": "passed"
    }
  ],
  "issues": [],
  "recommendations": []
}
```

## **9.4 问题严重程度**

| 级别       | 说明   | 建议操作   |
| -------- | ---- | ------ |
| Critical | 严重错误 | 停止下游制作 |
| High     | 重要问题 | 修正后继续  |
| Medium   | 中等问题 | 视情况修改  |
| Low      | 轻微问题 | 记录建议   |

# **10. GitHub 项目目录结构**

这是建议正式采用的仓库结构。

**animflow-skills/**

Recommended

可展开查看主要目录

skills/所有技能

master/animflow-orchestrator/

总控 Skill

creative/idea-development/

创意开发

creative/story-writing/

故事创作

creative/script-writing/

剧本创作

storyboard/storyboard-generation/

分镜生成

storyboard/shot-planning/

镜头规划

character/character-design/

角色设计

character/character-consistency/

角色一致性

scene/scene-design/

场景设计

animation/animation-planning/

动画规划

production/image-generation/

图像生成

production/video-generation/

视频生成

production/video-review-and-export/

视频检查和导出

shared/共享资源

schemas/

JSON Schema

templates/

数据模板

references/

专业参考资料

examples/

标准示例

skill-registry.json

技能注册表

tests/测试

metadata/

元数据测试

schemas/

Schema 测试

skills/

单技能测试

integration/

跨技能集成测试

完整目录：

```plaintext
animflow-skills/
│
├── README.md
├── SKILL_INDEX.md
├── CHANGELOG.md
├── CONTRIBUTING.md
├── LICENSE
│
├── skills/
│   ├── master/
│   │   └── animflow-orchestrator/
│   │       ├── SKILL.md
│   │       ├── references/
│   │       ├── templates/
│   │       └── examples/
│   │
│   ├── creative/
│   │   ├── idea-development/
│   │   ├── story-writing/
│   │   └── script-writing/
│   │
│   ├── storyboard/
│   │   ├── storyboard-generation/
│   │   └── shot-planning/
│   │
│   ├── character/
│   │   ├── character-design/
│   │   └── character-consistency/
│   │
│   ├── scene/
│   │   └── scene-design/
│   │
│   ├── animation/
│   │   └── animation-planning/
│   │
│   └── production/
│       ├── image-generation/
│       ├── video-generation/
│       └── video-review-and-export/
│
├── shared/
│   ├── skill-registry.json
│   ├── schemas/
│   ├── templates/
│   ├── references/
│   └── examples/
│
└── tests/
    ├── metadata/
    ├── schemas/
    ├── skills/
    └── integration/
```

每个子 Skill 的文件夹内部应根据需要补充：

```plaintext
skill-name/
├── SKILL.md
├── references/
├── templates/
├── examples/
└── schemas/
```

# **11. Skill 编写标准**

## **11.1 标准元数据**

每个 Skill 使用统一元数据：

```yaml
---
name: character-design
description: >
  Design animation characters based on story context,
  personality, visual style and production requirements.
version: 1.0.0
category: character
tags:
  - character
  - design
  - animation
inputs:
  - character_description
  - visual_style
outputs:
  - character_profile
  - character_design
dependencies: []
---
```

## **11.2 SKILL.md 标准章节**

每个 Skill 必须包括：

1. Purpose
2. When to Use
3. When Not to Use
4. Required Inputs
5. Optional Inputs
6. Execution Workflow
7. Output Specification
8. Quality Checklist
9. Error Handling
10. Examples
11. References

## **11.3 专业参考资料规范**

专业知识不要全部塞入 SKILL.md。

例如：

- character-design：角色造型、轮廓、色彩。
- storyboard-generation：分镜叙事、视觉节奏。
- shot-planning：景别、镜头运动、构图。
- animation-planning：动画规律、时间和动作设计。
- video-review-and-export：视频技术参数和质量检查。

具体内容放在 references 中，并在 SKILL.md 里明确说明何时读取。

## **11.4 Prompt 设计规范**

所有 Prompt 必须尽可能包含：

- Subject：主体。
- Action：动作。
- Environment：环境。
- Composition：构图。
- Camera：镜头。
- Lighting：光照。
- Style：视觉风格。
- Constraints：约束条件。
- References：参考素材。

同时需要避免：

- 重复描述。
- 相互冲突的约束。
- 不必要的风格词堆叠。
- 丢失角色身份特征。
- 擅自引入新剧情。

# **12. 测试与验收标准**

## **12.1 测试类别**

| 测试类型             | 内容         |
| ---------------- | ---------- |
| Metadata Test    | 元数据和命名     |
| Registry Test    | 技能注册和路径    |
| Schema Test      | JSON 数据有效性 |
| Input Test       | 输入识别       |
| Output Test      | 输出完整性      |
| Task Test        | 任务完成质量     |
| Consistency Test | 项目上下文一致性   |
| Regression Test  | 版本修改回归     |
| Integration Test | 多技能协作      |

## **12.2 单 Skill 测试**

每个 Skill 至少准备 5 个测试用例：

1. 标准输入。
2. 最小输入。
3. 缺少可选参数。
4. 输入不完整。
5. 约束冲突或异常输入。

角色和视觉类 Skills 还必须加入图像参考案例。

## **12.3 Master Skill 测试**

至少测试：

- 只生成故事。
- 只生成角色。
- 只生成分镜。
- 完整动画制作。
- 已有项目资产的续作。
- 用户修改角色。
- 某个 Skill 失败。
- 用户跳过审批。
- 用户改变视觉风格。
- 仅要求视频质量检查。

## **12.4 集成测试**

使用统一案例：

**30 秒 2D 小猫动画。**

检查以下项目：

- 故事是否完整。
- 剧本是否符合故事。
- 分镜是否对应剧本。
- 角色设定是否统一。
- 场景是否匹配镜头。
- 图像生成是否遵守约束。
- 动画规划是否符合分镜。
- 视频生成是否符合动画规划。
- 最终检查是否发现问题。

## **12.5 验收指标**

以下为 v1.0 开发目标：

| 指标                | 目标         |
| ----------------- | ---------- |
| Skill 元数据有效率      | 100%       |
| Schema 校验通过率      | 100%       |
| 核心 Skill 测试覆盖     | 每个至少 5 个案例 |
| Registry 路径有效率    | 100%       |
| 核心依赖可解析率          | 100%       |
| Master Skill 场景测试 | 至少 10 个    |
| 完整流程集成测试          | 至少 3 个     |
| 严重数据结构错误          | 0 个        |

# **13. 开发路线图**

建议按照以下顺序实施。

## **AnimFlow Skills v1.0 开发计划**

1. **Phase 1 — Foundation**

   第一优先级
   - 仓库初始化。
   - 统一 Skill 模板。
   - Registry 结构。
   - Project / Asset / Character / Scene Schema。
   - Master Skill 初版。
2. **Phase 2 — Creative & Storyboard**
   - idea-development
   - story-writing
   - script-writing
   - storyboard-generation
   - shot-planning
3. **Phase 3 — Visual Development**
   - character-design
   - character-consistency
   - scene-design
   - image-generation
4. **Phase 4 — Animation Production**
   - animation-planning
   - video-generation
   - video-review-and-export
5. **Phase 5 — Integration & Validation**
   - 完整 Master 协调测试。
   - 数据传递测试。
   - 质量控制测试。
   - 示例项目。
   - 文档完善。

建议开发时不要一次性编写所有 Skill。先让前 5 个技能形成真实的数据传递，再开发视觉和视频制作部分。

# **14. 版本管理与扩展规范**

## **14.1 Skill 版本**

采用 SemVer：

- PATCH：修正文档、示例或规则。
- MINOR：增加可选输入或兼容能力。
- MAJOR：不兼容的输入输出修改。

## **14.2 Schema 版本**

Schema 独立管理，不要求与 Skill 版本完全一致。

例如：

```plaintext
AnimFlow Skills: 1.0.0
Project Schema: 1.0.0
Character Schema: 1.0.0
Animation Schema: 1.0.0
```

## **14.3 新增 Skill**

新增 Skill 必须满足：

1. 具有明确任务边界。
2. 不与现有 Skill 重复。
3. 定义输入和输出。
4. 定义依赖关系。
5. 提供测试案例。
6. 更新 Registry。
7. 更新 Skill Index。
8. 检查 Master Skill 是否需要调整技能选择规则。

## **14.4 后续可扩展 Skills**

这些不属于当前 12 个核心 Skills，不应在 v1.0 中作为已实现能力。

| 扩展方向 | 候选 Skill                                       |
| ---- | ---------------------------------------------- |
| 角色   | facial-expression-design、character-rigging     |
| 动画   | motion-capture、lip-sync、physics-animation      |
| 场景   | environment-layout、lighting-design             |
| 音频   | voice-generation、music-generation、sound-design |
| 后期   | video-editing、compositing、color-grading        |
| 3D   | 3d-modeling、material-design、camera-rigging     |
| 制作管理 | production-scheduling、asset-validation         |

# **15. 最终项目交付标准**

AnimFlow Skills v1.0 完成时，GitHub 仓库应包含以下内容：

| 交付物             | 数量  |
| --------------- | --- |
| Master Skill    | 1   |
| 专业子 Skills      | 12  |
| Skill Packs     | 8   |
| Skill Registry  | 1   |
| 核心 JSON Schemas | 10+ |
| 通用模板            | 6+  |
| 专业参考资料          | 8+  |
| Skill 测试案例      | 60+ |
| Master 场景测试     | 10+ |
| 集成测试场景          | 3+  |
| 完整示例项目          | 1   |

以上数量是建议的开发验收目标。

## **最终架构决策**

# **AnimFlow Skills v1.0**

最终项目结构

# **1**

**Master Skill**

总控协调

# **12**

**Specialized Skills**

专业任务

# **8**

**Skill Packs**

技能分类

# **1**

**Registry**

技能索引

**统一规范**

- Markdown + YAML：技能说明。
- JSON Schema：数据协议。
- Registry：技能发现。
- References：专业知识。
- Examples：使用示例。
- Tests：质量验证。

**最重要的架构结论：**

AnimFlow Skills 采用「1 个总控 Skill + 12 个专业子 Skills + 统一 Registry + 共享数据规范」的架构。

Master Skill 不替代专业 Skills，也不重复存储专业知识。它只负责理解目标、规划任务、协调技能、传递数据和控制质量。

专业 Skills 不直接依赖彼此的对话历史，而是通过统一 Schema 交换结果。

这样整个项目才能真正做到模块化、可复用、可扩展，并且能够逐步适配不同的 AI Agent 平台。
