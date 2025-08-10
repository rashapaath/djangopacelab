const express = require('express');
const { query, validationResult } = require('express-validator');
const User = require('../models/User');
const Blog = require('../models/Blog');
const { auth } = require('../middleware/auth');

const router = express.Router();

// @route   GET /api/users
// @desc    Get all users with pagination
// @access  Public
router.get('/', [
  query('page')
    .optional()
    .isInt({ min: 1 })
    .withMessage('Page must be a positive integer'),
  query('limit')
    .optional()
    .isInt({ min: 1, max: 50 })
    .withMessage('Limit must be between 1 and 50'),
  query('search')
    .optional()
    .trim()
    .isLength({ min: 1 })
    .withMessage('Search query must not be empty')
], async (req, res) => {
  try {
    const { page = 1, limit = 10, search } = req.query;
    
    // Build query
    const query = {};
    
    if (search) {
      query.$or = [
        { name: { $regex: search, $options: 'i' } },
        { bio: { $regex: search, $options: 'i' } }
      ];
    }

    // Execute query with pagination
    const users = await User.find(query)
      .select('name email avatar bio createdAt')
      .sort({ createdAt: -1 })
      .limit(limit * 1)
      .skip((page - 1) * limit)
      .exec();

    // Get total count
    const total = await User.countDocuments(query);

    res.json({
      users,
      pagination: {
        currentPage: parseInt(page),
        totalPages: Math.ceil(total / limit),
        totalUsers: total,
        hasNext: page * limit < total,
        hasPrev: page > 1
      }
    });

  } catch (error) {
    console.error('Get users error:', error);
    res.status(500).json({ message: 'Server error while fetching users' });
  }
});

// @route   GET /api/users/:id
// @desc    Get user profile by ID
// @access  Public
router.get('/:id', async (req, res) => {
  try {
    const user = await User.findById(req.params.id)
      .select('name email avatar bio createdAt');

    if (!user) {
      return res.status(404).json({ message: 'User not found' });
    }

    // Get user's published blog posts count
    const blogCount = await Blog.countDocuments({ 
      author: req.params.id, 
      status: 'published' 
    });

    // Get user's total views
    const totalViews = await Blog.aggregate([
      { $match: { author: user._id, status: 'published' } },
      { $group: { _id: null, totalViews: { $sum: '$views' } } }
    ]);

    const userProfile = {
      ...user.toObject(),
      blogCount,
      totalViews: totalViews[0]?.totalViews || 0
    };

    res.json({ user: userProfile });

  } catch (error) {
    console.error('Get user error:', error);
    if (error.kind === 'ObjectId') {
      return res.status(404).json({ message: 'User not found' });
    }
    res.status(500).json({ message: 'Server error while fetching user' });
  }
});

// @route   GET /api/users/:id/blogs
// @desc    Get blogs by a specific user
// @access  Public
router.get('/:id/blogs', [
  query('page')
    .optional()
    .isInt({ min: 1 })
    .withMessage('Page must be a positive integer'),
  query('limit')
    .optional()
    .isInt({ min: 1, max: 50 })
    .withMessage('Limit must be between 1 and 50')
], async (req, res) => {
  try {
    const { page = 1, limit = 10 } = req.query;
    const userId = req.params.id;

    // Check if user exists
    const user = await User.findById(userId);
    if (!user) {
      return res.status(404).json({ message: 'User not found' });
    }

    // Get user's published blogs
    const blogs = await Blog.find({ 
      author: userId, 
      status: 'published' 
    })
      .populate('author', 'name email avatar')
      .sort({ createdAt: -1 })
      .limit(limit * 1)
      .skip((page - 1) * limit)
      .exec();

    // Get total count
    const total = await Blog.countDocuments({ 
      author: userId, 
      status: 'published' 
    });

    res.json({
      blogs,
      author: {
        name: user.name,
        email: user.email,
        avatar: user.avatar,
        bio: user.bio
      },
      pagination: {
        currentPage: parseInt(page),
        totalPages: Math.ceil(total / limit),
        totalBlogs: total,
        hasNext: page * limit < total,
        hasPrev: page > 1
      }
    });

  } catch (error) {
    console.error('Get user blogs error:', error);
    if (error.kind === 'ObjectId') {
      return res.status(404).json({ message: 'User not found' });
    }
    res.status(500).json({ message: 'Server error while fetching user blogs' });
  }
});

// @route   GET /api/users/stats/top-authors
// @desc    Get top authors by blog count and views
// @access  Public
router.get('/stats/top-authors', async (req, res) => {
  try {
    const topAuthors = await Blog.aggregate([
      { $match: { status: 'published' } },
      {
        $group: {
          _id: '$author',
          blogCount: { $sum: 1 },
          totalViews: { $sum: '$views' },
          totalLikes: { $sum: { $size: '$likes' } }
        }
      },
      { $sort: { totalViews: -1 } },
      { $limit: 10 },
      {
        $lookup: {
          from: 'users',
          localField: '_id',
          foreignField: '_id',
          as: 'userInfo'
        }
      },
      { $unwind: '$userInfo' },
      {
        $project: {
          _id: 1,
          name: '$userInfo.name',
          email: '$userInfo.email',
          avatar: '$userInfo.avatar',
          blogCount: 1,
          totalViews: 1,
          totalLikes: 1
        }
      }
    ]);

    res.json({ topAuthors });

  } catch (error) {
    console.error('Get top authors error:', error);
    res.status(500).json({ message: 'Server error while fetching top authors' });
  }
});

module.exports = router; 