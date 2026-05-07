# SPDX-FileCopyrightText: Copyright (c) 2021 NVIDIA CORPORATION & AFFILIATES. All rights reserved.
# SPDX-License-Identifier: BSD-3-Clause
# 
# Redistribution and use in source and binary forms, with or without
# modification, are permitted provided that the following conditions are met:
#
# 1. Redistributions of source code must retain the above copyright notice, this
# list of conditions and the following disclaimer.
#
# 2. Redistributions in binary form must reproduce the above copyright notice,
# this list of conditions and the following disclaimer in the documentation
# and/or other materials provided with the distribution.
#
# 3. Neither the name of the copyright holder nor the names of its
# contributors may be used to endorse or promote products derived from
# this software without specific prior written permission.
#
# THIS SOFTWARE IS PROVIDED BY THE COPYRIGHT HOLDERS AND CONTRIBUTORS "AS IS"
# AND ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, BUT NOT LIMITED TO, THE
# IMPLIED WARRANTIES OF MERCHANTABILITY AND FITNESS FOR A PARTICULAR PURPOSE ARE
# DISCLAIMED. IN NO EVENT SHALL THE COPYRIGHT HOLDER OR CONTRIBUTORS BE LIABLE
# FOR ANY DIRECT, INDIRECT, INCIDENTAL, SPECIAL, EXEMPLARY, OR CONSEQUENTIAL
# DAMAGES (INCLUDING, BUT NOT LIMITED TO, PROCUREMENT OF SUBSTITUTE GOODS OR
# SERVICES; LOSS OF USE, DATA, OR PROFITS; OR BUSINESS INTERRUPTION) HOWEVER
# CAUSED AND ON ANY THEORY OF LIABILITY, WHETHER IN CONTRACT, STRICT LIABILITY,
# OR TORT (INCLUDING NEGLIGENCE OR OTHERWISE) ARISING IN ANY WAY OUT OF THE USE
# OF THIS SOFTWARE, EVEN IF ADVISED OF THE POSSIBILITY OF SUCH DAMAGE.
#
# Copyright (c) 2021 ETH Zurich, Nikita Rudin
# 版权所有 (c) 2021 ETH 苏黎世联邦理工学院，Nikita Rudin

# 导入 legged_gym 根目录和环境目录路径
from legged_gym import LEGGED_GYM_ROOT_DIR, LEGGED_GYM_ENVS_DIR

# 导入 A1 机器人的配置类
from legged_gym.envs.a1.a1_config import A1RoughCfg, A1RoughCfgPPO

# 导入基础足式机器人类
from .base.legged_robot import LeggedRobot

# 导入 Anymal-C 机器人和相关配置
from .anymal_c.anymal import Anymal
from .anymal_c.mixed_terrains.anymal_c_rough_config import AnymalCRoughCfg, AnymalCRoughCfgPPO
from .anymal_c.flat.anymal_c_flat_config import AnymalCFlatCfg, AnymalCFlatCfgPPO

# 导入 Anymal-B 机器人配置
from .anymal_b.anymal_b_config import AnymalBRoughCfg, AnymalBRoughCfgPPO

# 导入 Cassie 机器人和相关配置
from .cassie.cassie import Cassie
from .cassie.cassie_config import CassieRoughCfg, CassieRoughCfgPPO

# 导入 A1 机器人配置
from .a1.a1_config import A1RoughCfg, A1RoughCfgPPO


import os

# 导入任务注册器，用于注册不同的机器人任务
from legged_gym.utils.task_registry import task_registry

# 注册各种机器人任务到任务注册表中
# 格式：task_registry.register(任务名称, 机器人类, 环境配置, PPO训练配置)

# 注册 Anymal-C 粗糙地形任务
task_registry.register( "anymal_c_rough", Anymal, AnymalCRoughCfg(), AnymalCRoughCfgPPO() )
# 注册 Anymal-C 平坦地形任务
task_registry.register( "anymal_c_flat", Anymal, AnymalCFlatCfg(), AnymalCFlatCfgPPO() )
# 注册 Anymal-B 粗糙地形任务
task_registry.register( "anymal_b", Anymal, AnymalBRoughCfg(), AnymalBRoughCfgPPO() )
# 注册 A1 机器人任务
task_registry.register( "a1", LeggedRobot, A1RoughCfg(), A1RoughCfgPPO() )
# 注册 Cassie 机器人任务
task_registry.register( "cassie", Cassie, CassieRoughCfg(), CassieRoughCfgPPO() )
