/**
 * @fileoverview gRPC-Web generated client stub for video_intelligence
 * @enhanceable
 * @public
 */

// GENERATED CODE -- DO NOT EDIT!


/* eslint-disable */
// @ts-nocheck



const grpc = {};
grpc.web = require('grpc-web');

const proto = {};
proto.video_intelligence = require('./video_service_pb.js');

/**
 * @param {string} hostname
 * @param {?Object} credentials
 * @param {?grpc.web.ClientOptions} options
 * @constructor
 * @struct
 * @final
 */
proto.video_intelligence.VideoIntelligenceClient =
    function(hostname, credentials, options) {
  if (!options) options = {};
  options.format = 'text';

  /**
   * @private @const {!grpc.web.GrpcWebClientBase} The client
   */
  this.client_ = new grpc.web.GrpcWebClientBase(options);

  /**
   * @private @const {string} The hostname
   */
  this.hostname_ = hostname.replace(/\/+$/, '');

};


/**
 * @param {string} hostname
 * @param {?Object} credentials
 * @param {?grpc.web.ClientOptions} options
 * @constructor
 * @struct
 * @final
 */
proto.video_intelligence.VideoIntelligencePromiseClient =
    function(hostname, credentials, options) {
  if (!options) options = {};
  options.format = 'text';

  /**
   * @private @const {!grpc.web.GrpcWebClientBase} The client
   */
  this.client_ = new grpc.web.GrpcWebClientBase(options);

  /**
   * @private @const {string} The hostname
   */
  this.hostname_ = hostname.replace(/\/+$/, '');

};


/**
 * @const
 * @type {!grpc.web.MethodDescriptor<
 *   !proto.video_intelligence.UploadVideoRequest,
 *   !proto.video_intelligence.UploadVideoResponse>}
 */
const methodDescriptor_VideoIntelligence_UploadVideo = new grpc.web.MethodDescriptor(
  '/video_intelligence.VideoIntelligence/UploadVideo',
  grpc.web.MethodType.UNARY,
  proto.video_intelligence.UploadVideoRequest,
  proto.video_intelligence.UploadVideoResponse,
  /**
   * @param {!proto.video_intelligence.UploadVideoRequest} request
   * @return {!Uint8Array}
   */
  function(request) {
    return request.serializeBinary();
  },
  proto.video_intelligence.UploadVideoResponse.deserializeBinary
);


/**
 * @param {!proto.video_intelligence.UploadVideoRequest} request The
 *     request proto
 * @param {?Object<string, string>} metadata User defined
 *     call metadata
 * @param {function(?grpc.web.RpcError, ?proto.video_intelligence.UploadVideoResponse)}
 *     callback The callback function(error, response)
 * @return {!grpc.web.ClientReadableStream<!proto.video_intelligence.UploadVideoResponse>|undefined}
 *     The XHR Node Readable Stream
 */
proto.video_intelligence.VideoIntelligenceClient.prototype.uploadVideo =
    function(request, metadata, callback) {
  return this.client_.rpcCall(this.hostname_ +
      '/video_intelligence.VideoIntelligence/UploadVideo',
      request,
      metadata || {},
      methodDescriptor_VideoIntelligence_UploadVideo,
      callback);
};


/**
 * @param {!proto.video_intelligence.UploadVideoRequest} request The
 *     request proto
 * @param {?Object<string, string>=} metadata User defined
 *     call metadata
 * @return {!Promise<!proto.video_intelligence.UploadVideoResponse>}
 *     Promise that resolves to the response
 */
proto.video_intelligence.VideoIntelligencePromiseClient.prototype.uploadVideo =
    function(request, metadata) {
  return this.client_.unaryCall(this.hostname_ +
      '/video_intelligence.VideoIntelligence/UploadVideo',
      request,
      metadata || {},
      methodDescriptor_VideoIntelligence_UploadVideo);
};


/**
 * @const
 * @type {!grpc.web.MethodDescriptor<
 *   !proto.video_intelligence.ChatMessageRequest,
 *   !proto.video_intelligence.ChatMessageResponse>}
 */
const methodDescriptor_VideoIntelligence_SendMessage = new grpc.web.MethodDescriptor(
  '/video_intelligence.VideoIntelligence/SendMessage',
  grpc.web.MethodType.UNARY,
  proto.video_intelligence.ChatMessageRequest,
  proto.video_intelligence.ChatMessageResponse,
  /**
   * @param {!proto.video_intelligence.ChatMessageRequest} request
   * @return {!Uint8Array}
   */
  function(request) {
    return request.serializeBinary();
  },
  proto.video_intelligence.ChatMessageResponse.deserializeBinary
);


/**
 * @param {!proto.video_intelligence.ChatMessageRequest} request The request proto
 * @param {?Object<string, string>=} metadata User defined call metadata
 * @param {function(?grpc.web.RpcError, ?proto.video_intelligence.ChatMessageResponse)} callback
 * @return {!grpc.web.ClientReadableStream<!proto.video_intelligence.ChatMessageResponse>|undefined}
 */
proto.video_intelligence.VideoIntelligenceClient.prototype.sendMessage =
    function(request, metadata, callback) {
  return this.client_.rpcCall(this.hostname_ +
      '/video_intelligence.VideoIntelligence/SendMessage',
      request,
      metadata || {},
      methodDescriptor_VideoIntelligence_SendMessage,
      callback);
};


/**
 * @param {!proto.video_intelligence.ChatMessageRequest} request The request proto
 * @param {?Object<string, string>=} metadata User defined call metadata
 * @return {!Promise<!proto.video_intelligence.ChatMessageResponse>}
 */
proto.video_intelligence.VideoIntelligencePromiseClient.prototype.sendMessage =
    function(request, metadata) {
  return this.client_.unaryCall(this.hostname_ +
      '/video_intelligence.VideoIntelligence/SendMessage',
      request,
      metadata || {},
      methodDescriptor_VideoIntelligence_SendMessage);
};


/**
 * @const
 * @type {!grpc.web.MethodDescriptor<
 *   !proto.video_intelligence.ChatHistoryRequest,
 *   !proto.video_intelligence.ChatHistoryResponse>}
 */
const methodDescriptor_VideoIntelligence_GetChatHistory = new grpc.web.MethodDescriptor(
  '/video_intelligence.VideoIntelligence/GetChatHistory',
  grpc.web.MethodType.UNARY,
  proto.video_intelligence.ChatHistoryRequest,
  proto.video_intelligence.ChatHistoryResponse,
  /**
   * @param {!proto.video_intelligence.ChatHistoryRequest} request
   * @return {!Uint8Array}
   */
  function(request) {
    return request.serializeBinary();
  },
  proto.video_intelligence.ChatHistoryResponse.deserializeBinary
);


/**
 * @param {!proto.video_intelligence.ChatHistoryRequest} request
 * @param {?Object<string, string>=} metadata
 * @param {function(?grpc.web.RpcError, ?proto.video_intelligence.ChatHistoryResponse)} callback
 * @return {!grpc.web.ClientReadableStream<!proto.video_intelligence.ChatHistoryResponse>|undefined}
 */
proto.video_intelligence.VideoIntelligenceClient.prototype.getChatHistory =
    function(request, metadata, callback) {
  return this.client_.rpcCall(this.hostname_ +
      '/video_intelligence.VideoIntelligence/GetChatHistory',
      request,
      metadata || {},
      methodDescriptor_VideoIntelligence_GetChatHistory,
      callback);
};


/**
 * @param {!proto.video_intelligence.ChatHistoryRequest} request
 * @param {?Object<string, string>=} metadata
 * @return {!Promise<!proto.video_intelligence.ChatHistoryResponse>}
 */
proto.video_intelligence.VideoIntelligencePromiseClient.prototype.getChatHistory =
    function(request, metadata) {
  return this.client_.unaryCall(this.hostname_ +
      '/video_intelligence.VideoIntelligence/GetChatHistory',
      request,
      metadata || {},
      methodDescriptor_VideoIntelligence_GetChatHistory);
};


/**
 * @const
 * @type {!grpc.web.MethodDescriptor<
 *   !proto.video_intelligence.ArtifactRequest,
 *   !proto.video_intelligence.ArtifactResponse>}
 */
const methodDescriptor_VideoIntelligence_GenerateArtifact = new grpc.web.MethodDescriptor(
  '/video_intelligence.VideoIntelligence/GenerateArtifact',
  grpc.web.MethodType.UNARY,
  proto.video_intelligence.ArtifactRequest,
  proto.video_intelligence.ArtifactResponse,
  /**
   * @param {!proto.video_intelligence.ArtifactRequest} request
   * @return {!Uint8Array}
   */
  function(request) {
    return request.serializeBinary();
  },
  proto.video_intelligence.ArtifactResponse.deserializeBinary
);


/**
 * @param {!proto.video_intelligence.ArtifactRequest} request
 * @param {?Object<string, string>=} metadata
 * @param {function(?grpc.web.RpcError, ?proto.video_intelligence.ArtifactResponse)} callback
 * @return {!grpc.web.ClientReadableStream<!proto.video_intelligence.ArtifactResponse>|undefined}
 */
proto.video_intelligence.VideoIntelligenceClient.prototype.generateArtifact =
    function(request, metadata, callback) {
  return this.client_.rpcCall(this.hostname_ +
      '/video_intelligence.VideoIntelligence/GenerateArtifact',
      request,
      metadata || {},
      methodDescriptor_VideoIntelligence_GenerateArtifact,
      callback);
};


/**
 * @param {!proto.video_intelligence.ArtifactRequest} request
 * @param {?Object<string, string>=} metadata
 * @return {!Promise<!proto.video_intelligence.ArtifactResponse>}
 */
proto.video_intelligence.VideoIntelligencePromiseClient.prototype.generateArtifact =
    function(request, metadata) {
  return this.client_.unaryCall(this.hostname_ +
      '/video_intelligence.VideoIntelligence/GenerateArtifact',
      request,
      metadata || {},
      methodDescriptor_VideoIntelligence_GenerateArtifact);
};


/**
 * @const
 * @type {!grpc.web.MethodDescriptor<
 *   !proto.video_intelligence.ListSessionsRequest,
 *   !proto.video_intelligence.ListSessionsResponse>}
 */
const methodDescriptor_VideoIntelligence_ListSessions = new grpc.web.MethodDescriptor(
  '/video_intelligence.VideoIntelligence/ListSessions',
  grpc.web.MethodType.UNARY,
  proto.video_intelligence.ListSessionsRequest,
  proto.video_intelligence.ListSessionsResponse,
  /**
   * @param {!proto.video_intelligence.ListSessionsRequest} request
   * @return {!Uint8Array}
   */
  function(request) {
    return request.serializeBinary();
  },
  proto.video_intelligence.ListSessionsResponse.deserializeBinary
);


/**
 * @param {!proto.video_intelligence.ListSessionsRequest} request
 * @param {?Object<string, string>=} metadata
 * @param {function(?grpc.web.RpcError, ?proto.video_intelligence.ListSessionsResponse)} callback
 * @return {!grpc.web.ClientReadableStream<!proto.video_intelligence.ListSessionsResponse>|undefined}
 */
proto.video_intelligence.VideoIntelligenceClient.prototype.listSessions =
    function(request, metadata, callback) {
  return this.client_.rpcCall(this.hostname_ +
      '/video_intelligence.VideoIntelligence/ListSessions',
      request,
      metadata || {},
      methodDescriptor_VideoIntelligence_ListSessions,
      callback);
};


/**
 * @param {!proto.video_intelligence.ListSessionsRequest} request
 * @param {?Object<string, string>=} metadata
 * @return {!Promise<!proto.video_intelligence.ListSessionsResponse>}
 */
proto.video_intelligence.VideoIntelligencePromiseClient.prototype.listSessions =
    function(request, metadata) {
  return this.client_.unaryCall(this.hostname_ +
      '/video_intelligence.VideoIntelligence/ListSessions',
      request,
      metadata || {},
      methodDescriptor_VideoIntelligence_ListSessions);
};


module.exports = proto.video_intelligence;
